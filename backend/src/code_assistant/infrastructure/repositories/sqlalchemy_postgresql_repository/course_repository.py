from datetime import datetime
from typing import List, Optional, Dict
from sqlalchemy import asc, desc, select, func
from sqlalchemy.orm import aliased, selectinload
from sqlalchemy.ext.asyncio import AsyncSession

# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    course_repository_interface import ICourseRepository

# Domain Entities
from src.code_assistant.domain.entities.course import Course

# DB Models
from src.code_assistant.infrastructure.db_config import (
    CourseDBModel, AccountDBModel, LectureDBModel, ExerciseDBModel,
    InstitutionDBModel
)

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    course_db_to_entity_converter import CourseDBToEntityConverter

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


class CourseRepository(ICourseRepository):

    def __init__(self, db: AsyncSession):
        self._db = db


    async def create_course(self, institution_id: int, title: str,
            description: str, created_at: datetime, instructor_email: str,
            student_emails: List[str] | None = None
        ) -> Course:

        try:
            institution_query = select(InstitutionDBModel).filter_by(
                institution_id=institution_id
            )
            institution_query_result = await self._db.execute(institution_query)

            institution = institution_query_result.scalar_one_or_none()

            if institution is None:
                raise NoRecordFound("Institution not found")

            instructor_query = select(AccountDBModel).filter_by(
                email=instructor_email
            )

            instructor_query_result = await self._db.execute(instructor_query)

            existing_instructor = instructor_query_result.scalar_one_or_none()

            if existing_instructor is None:
                raise NoRecordFound("Instructor not found")

            students = []

            if student_emails is not None:
                for student_email in student_emails:
                    student_query = select(AccountDBModel).filter_by(
                        email=student_email
                    )
                    student_query_result = await self._db.execute(student_query)
                    student = student_query_result.scalar_one_or_none()

                    if student is None:
                        raise NoRecordFound(f"No account found for {student_email}")

                    students.append(student)


            course = CourseDBModel(
                institution_id=institution.institution_id,
                title=title,
                description=description,
                created_at=created_at
            )

            course.students = students
            course.instructor = existing_instructor

            self._db.add(course)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            new_course = await self.find_one_course(course.course_id, institution_id)

            if new_course is None:
                raise NoRecordFound("Created course could not be retrieved.")

            return new_course


    async def find_one_course(self, course_id: int, institution_id: int
        ) -> Optional[Course]:

        try:
            query = select(CourseDBModel).filter_by(
                course_id=course_id, institution_id=institution_id
            )

            result = await self._db.execute(query)

            course = result.scalars().unique().first()

            if course is not None:
                return await CourseDBToEntityConverter.db_to_entity(course)
            return None

        except Exception:
            raise


    async def find_account_courses(self, account_id: int, institution_id: int
        ) -> List[Course]:
        try:
            account_query = select(AccountDBModel).filter_by(
                account_id=account_id, institution_id=institution_id
            )
            account_query_result = await self._db.execute(account_query)

            account = account_query_result.scalar_one_or_none()

            if account is None:
                raise NoRecordFound("Account not found")

            student_courses = await account.awaitable_attrs.student_courses
            instructor_courses = await account.awaitable_attrs.instructor_courses

            # using elif since instructors cannot be students
            courses = []
            if student_courses:
                for course in student_courses:
                    courses.append(
                        await CourseDBToEntityConverter.db_to_entity(course)
                    )
            elif instructor_courses:
                for course in instructor_courses:
                    courses.append(
                        await CourseDBToEntityConverter.db_to_entity(course)
                    )

            return courses
        except NoRecordFound:
            raise


    async def find_institution_courses(
            self,
            institution_id: int,
            page: int,
            courses_per_page: int,
            sort_id: str | None = None,
            sort_direction: str | None = None,
            filter_constraint: Dict[str, object] | None = None,
        ) -> tuple[List[Course], int]:

        try:
            Instructor_Alias = aliased(AccountDBModel, name='instructor')
            full_name = func.concat(
                Instructor_Alias.first_name, ' ', Instructor_Alias.last_name
            )

            sortable_columns = {
                "TITLE":            CourseDBModel.title,
                "CREATED_AT":       CourseDBModel.created_at,
                "INSTRUCTOR_NAME":  full_name,
            }
            column = sortable_columns.get(
                (sort_id or "").upper(), CourseDBModel.title
            )
            direction = {"ASC": asc, "DESC": desc}.get(
                (sort_direction or "").upper(), desc
            )
            order_by_clause = direction(column)

            base_query = select(
                CourseDBModel,
                full_name.label('instructor_name'),
                func.count(AccountDBModel.account_id.distinct()).label("students"),
                func.count(LectureDBModel.lecture_id.distinct()).label("lectures"),
                func.count(ExerciseDBModel.exercise_id.distinct()).label("exercises")
            ).join(
                Instructor_Alias,
                CourseDBModel.instructor_id == Instructor_Alias.account_id
            ).join(
                CourseDBModel.students, isouter=True
            ).join(
                CourseDBModel.lectures, isouter=True
            ).join(
                CourseDBModel.exercises, isouter=True
            ).filter(
                CourseDBModel.institution_id == institution_id
            )

            count_query = select(
                func.count()
            ).select_from(CourseDBModel).filter(
                CourseDBModel.institution_id == institution_id
            )

            if filter_constraint is not None:
                base_query = base_query.filter(
                    CourseDBModel.title.ilike(f"%{filter_constraint['title']}%"),
                    full_name.ilike(f"%{filter_constraint['instructor_name']}%")
                )
                count_query = count_query.filter(
                    CourseDBModel.title.ilike(f"%{filter_constraint['title']}%")
                )

            course_query = base_query.order_by(order_by_clause).group_by(
                CourseDBModel.course_id,
                Instructor_Alias.first_name,
                Instructor_Alias.last_name
            ).limit(courses_per_page).offset((page - 1) * courses_per_page)

            course_query_results = await self._db.execute(course_query)
            courses_db = course_query_results.scalars().unique().all()

            total_courses = (await self._db.execute(count_query)).scalar_one()

            courses = []
            for course_db in courses_db:
                course = await CourseDBToEntityConverter.db_to_entity(course_db)
                courses.append(course)

            return courses, total_courses

        except Exception:
            raise


    async def update_course(self, course_id: int, institution_id: int, title: str, description: str,
            created_at: datetime, instructor_email: str,
            student_emails: List[str] | None = None
        ) -> Course | None:

        try:
            # Find instructor or raise error
            instructor_query = select(AccountDBModel).filter_by(
                email=instructor_email
            )
            instructor_query_result = await self._db.execute(instructor_query)

            existing_instructor = instructor_query_result.scalar_one_or_none()

            if existing_instructor is None:
                raise Exception("Instructor not found")

            updated_instructor = existing_instructor

            # Find list of students enrolled and update it
            updated_students = []
            if student_emails is not None:
                for student_email in student_emails:
                    # Find student or raise error
                    student_query = select(AccountDBModel).filter_by(
                        email=student_email
                    )

                    student_query_result = await self._db.execute(student_query)

                    existing_student = student_query_result.scalar_one_or_none()

                    if existing_student is None:
                        raise Exception(
                            f"Student email: {student_email} not found"
                        )

                    updated_students.append(existing_student)

            result = await self._db.execute(
                select(CourseDBModel)
                .options(
                    selectinload(CourseDBModel.instructor),
                    selectinload(CourseDBModel.students)
                )
                .filter_by(course_id=course_id, institution_id=institution_id)
            )

            course = result.scalar_one_or_none()

            if course is None:
                raise NoRecordFound("Course not found")

            course.title = title
            course.description = description
            course.created_at = created_at
            course.instructor = updated_instructor
            course.students = updated_students

            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            updated_course = await self.find_one_course(course_id=course_id, institution_id=institution_id)

            if updated_course is not None:
                return updated_course

            return None


    async def delete_course(self, course_id: int, institution_id: int) -> int:
        try:
            query = select(CourseDBModel).filter_by(
                course_id=course_id, institution_id=institution_id
            )
            result = await self._db.execute(query)
            course = result.scalars().first()

            await self._db.delete(course)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return course_id
