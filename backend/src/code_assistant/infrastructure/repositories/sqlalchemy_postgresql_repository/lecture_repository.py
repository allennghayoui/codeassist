from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    lecture_repository_interface import ILectureRepository

# Domain Entities
from src.code_assistant.domain.entities.lecture import Lecture

# DB Models
from src.code_assistant.infrastructure.db_config import ( 
    LectureDBModel, CourseDBModel
)

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    lecture_db_to_entity_converter import LectureDBToEntityConverter

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


class LectureRepository(ILectureRepository):

    def __init__(self, db: AsyncSession):
        self._db = db

    async def create_lecture(self, name: str, lecture_slides_uri: str,
            course_id: int
        ) -> Lecture:
        try:
            existing_course = (await self._db.execute(
                select(CourseDBModel).filter_by(course_id=course_id)
            )).scalar_one_or_none()

            if existing_course is None:
                raise NoRecordFound("Course not found.")

            lecture = LectureDBModel(
                name=name,
                lecture_slides_uri=lecture_slides_uri
            )
            lecture.course = existing_course

            self._db.add(lecture)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await LectureDBToEntityConverter.db_to_entity(lecture)

    async def find_one_lecture(self, lecture_id: int) -> Optional[Lecture]:
        lecture = (await self._db.execute(
            select(LectureDBModel).filter_by(lecture_id=lecture_id)
        )).scalar_one_or_none()

        if lecture is None:
            raise NoRecordFound("Lecture not found.")

        return await LectureDBToEntityConverter.db_to_entity(lecture)

    async def find_all_lectures(self, target_course_id: int) -> List[Lecture]:
        lectures_db = (await self._db.execute(
            select(LectureDBModel).filter_by(course_id=target_course_id)
        )).scalars().all()

        lectures = []
        for lecture_db in lectures_db:
            lectures.append(
                await LectureDBToEntityConverter.db_to_entity(lecture_db)
            )
        return lectures

    async def update_lecture(self, lecture_id: int, name: str,
            lecture_slides_uri: str
        ) -> Lecture:
        try:
            lecture = (await self._db.execute(
                select(LectureDBModel).filter_by(lecture_id=lecture_id)
            )).scalar_one_or_none()

            if lecture is None:
                raise NoRecordFound("Lecture not found.")

            lecture.name = name
            lecture.lecture_slides_uri = lecture_slides_uri

            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await self.find_one_lecture(lecture_id=lecture_id)

    async def delete_lecture(self, lecture_id: int) -> int:
        try:
            lecture = (await self._db.execute(
                select(LectureDBModel).filter_by(lecture_id=lecture_id)
            )).scalar_one_or_none()

            if lecture is None:
                raise NoRecordFound(f"Lecture {lecture_id} not found.")

            await self._db.delete(lecture)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return lecture_id