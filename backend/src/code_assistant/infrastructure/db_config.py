import os
from typing import List, cast
from dotenv import load_dotenv
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import (
    Date, DateTime, String, Integer, Text, Numeric, ForeignKey, Column, Table,
    UniqueConstraint, Boolean, Index, CHAR, func
)
from sqlalchemy.dialects.postgresql import CITEXT, DOMAIN, VARCHAR, JSONB, ENUM
from sqlalchemy.ext.asyncio import AsyncAttrs, create_async_engine, async_sessionmaker

from src.code_assistant.domain.entities.exercise_status import ExerciseStatus
from src.code_assistant.domain.entities.permission import Permission
from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage

load_dotenv()


SQLALCHEMY_DATABASE_URI = f"{os.getenv("DATABASE_DRIVER")}://" + \
        f"{os.getenv("DATABASE_USER")}:{os.getenv("DATABASE_PASSWORD")}@" + \
            f"{os.getenv("DATABASE_HOST")}:{os.getenv("DATABASE_PORT")}/" + \
                f"{os.getenv("DATABASE_NAME")}"

engine = create_async_engine(SQLALCHEMY_DATABASE_URI)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


exercise_status_pg_enum = ENUM(
    ExerciseStatus,
    name="exercise_status",
    create_type=False,
)

programming_language_pg_enum = ENUM(
    ProgrammingLanguage,
    name="programming_language",
    create_type=False
)

permission_pg_enum = ENUM(
    Permission,
    name="permission",
    create_type=False,
    values_callable=lambda enum: [m.value for m in enum],
)


async def get_db():
#    async with engine.begin() as conn:
#        await conn.run_sync(Base.metadata.create_all)
    
    db = SessionLocal()
    
    try:
        yield db
    finally:
        await db.close()


class Base(AsyncAttrs, DeclarativeBase):
    ...


t_student_course_db_model = Table(
    'student_course',
    Base.metadata,
    Column(
        'student_id',
        Integer,
        ForeignKey("account.account_id"),
        primary_key=True
    ),
    
    Column(
        'course_id',
        Integer,
        ForeignKey("course.course_id"),
        primary_key=True
    )
)

t_exercise_prerequisite_exercise_db_model = Table(
    'exercise_prerequisite_exercise',
    Base.metadata,
    Column(
        'exercise_id',
        Integer,
        ForeignKey("exercise.exercise_id"),
        primary_key=True
    ),
    
    Column(
        'prerequisite_exercise_id',
        Integer,
        ForeignKey("exercise.exercise_id"),
        primary_key=True
    )
)

t_lecture_prerequisite_exercise_db_model = Table(
    'lecture_prerequisite_exercise',
    Base.metadata,
    Column(
        'exercise_id',
        Integer,
        ForeignKey("exercise.exercise_id"),
        primary_key=True
    ),
    
    Column(
        'prerequisite_lecture_id',
        Integer,
        ForeignKey("lecture.lecture_id"),
        primary_key=True
    )
)


CONCEPT_DIFFICULTY_DOMAIN = DOMAIN(
    "concept_difficulty_domain",
    Integer,
    check=r"VALUE BETWEEN 0 AND 5"
)

class ConceptFeedbackDBModel(Base):
    __tablename__ = 'concept_feedback'
    
    programming_concept_id = mapped_column(
        Integer, 
        ForeignKey('programming_concept.programming_concept_id'), 
        primary_key=True
    )
    
    exercise_feedback_id = mapped_column(
        Integer,
        ForeignKey('exercise_feedback.exercise_feedback_id'), 
        primary_key=True,
        nullable=False
    )
    
    programming_concept_name: Mapped[str] = mapped_column(
        VARCHAR(30), nullable=False
    )
    
    max_difficulty: Mapped[int] = mapped_column(Integer, nullable=False)
    
    difficulty: Mapped[int] = mapped_column(CONCEPT_DIFFICULTY_DOMAIN, nullable=False)
    
    programming_concepts: Mapped["ProgrammingConceptDBModel"] = relationship(
        back_populates='concept_feedbacks'
    )
    
    exercise_feedback: Mapped["ExerciseFeedbackDBModel"] = relationship(
        back_populates='programming_concept_feedbacks'
)


t_exercise_concept_db_model = Table(
    'exercise_concept',
    Base.metadata,
    Column(
        'exercise_id',
        Integer,
        ForeignKey("exercise.exercise_id"),
        primary_key=True
    ),
    
    Column(
        'programming_concept_id',
        Integer,
        ForeignKey("programming_concept.programming_concept_id"),
        primary_key=True
    )
)


class RolePermissionDBModel(Base):
    __tablename__ = "role_permission"

    role_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("role.role_id"),
        primary_key=True,
    )
    permission: Mapped[Permission] = mapped_column(
        permission_pg_enum,
        primary_key=True,
    )


# Backwards-compat alias for repo code that targets the underlying Table
# directly (insert/delete builders).
t_role_permission_db_model: Table = cast(Table, RolePermissionDBModel.__table__)


class AccountDBModel(Base):
    __tablename__ = 'account'
    
    account_id = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )
    
    first_name = mapped_column(String(50), nullable=False)
    last_name = mapped_column(String(50), nullable=False)
    date_of_birth = mapped_column(Date, nullable=False)
    
    email = mapped_column(CITEXT, unique=True, nullable=False)
    hashed_password = mapped_column(String(255), nullable=False)
    profile_biography = mapped_column(String(255), nullable=True)
    
    created_at = mapped_column(DateTime(True), nullable=False)
    updated_at = mapped_column(
        DateTime(True), nullable=False,
        server_default=func.now(), onupdate=func.now(),
    )
    institution_id: Mapped[int] = mapped_column(
        ForeignKey("institution.institution_id")
    )
    education_level_id: Mapped[int] = mapped_column(
        ForeignKey("education_level.education_level_id")
    )
    
    role_id: Mapped[int] = mapped_column(ForeignKey("role.role_id"))
    profile_picture_uri = mapped_column(String(255))
    
    password_reset_required = mapped_column(Boolean, nullable=False, default=False, server_default="false")
    
    education_level: Mapped['EducationLevelDBModel'] = relationship(
        'EducationLevelDBModel', back_populates='account', 
    )
    
    institution: Mapped['InstitutionDBModel'] = relationship(
        'InstitutionDBModel', back_populates='accounts', 
    )
    
    role: Mapped['RoleDBModel'] = relationship(
        'RoleDBModel', back_populates='accounts', 
    )
    
    chatbot_conversations: Mapped[List['ChatbotConversationDBModel']] = \
        relationship('ChatbotConversationDBModel', uselist=True,
            back_populates='student', 
        )
    
    instructor_courses: Mapped[List['CourseDBModel']] = relationship(
        'CourseDBModel',
        uselist=True,
        back_populates='instructor',
        
    )
    
    student_courses: Mapped[List['CourseDBModel']] = relationship(
        'CourseDBModel',
        uselist=True,
        secondary=t_student_course_db_model,
        back_populates="students",
        
    )
    
    exercise_solutions: Mapped[List['ExerciseSolutionDBModel']] = \
        relationship(
            'ExerciseSolutionDBModel', uselist=True, back_populates='student',
        )
    
    forgot_password_request: Mapped['ForgotPasswordRequestDBModel'] = relationship(
        'ForgotPasswordRequestDBModel', back_populates='account', uselist=False
    )


class ChatbotConversationDBModel(Base):
    __tablename__ = 'chatbot_conversation'
    
    chatbot_conversation_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, nullable=False, autoincrement=True
    )
    
    student_id: Mapped[int] = mapped_column(ForeignKey("account.account_id"))
    
    exercise_id: Mapped[int] = mapped_column(ForeignKey("exercise.exercise_id"))

    updated_at = mapped_column(
        DateTime(True), nullable=False,
        server_default=func.now(), onupdate=func.now(),
    )

    exercise: Mapped["ExerciseDBModel"] = relationship(
        "ExerciseDBModel", back_populates="chatbot_conversations",
    )

    student: Mapped["AccountDBModel"] = relationship(
        "AccountDBModel", back_populates="chatbot_conversations",
    )

    messages: Mapped[List["ChatbotConversationMessageDBModel"]] = relationship(
        "ChatbotConversationMessageDBModel",
        order_by="ChatbotConversationMessageDBModel.position",
        cascade="all, delete-orphan",
    )


class ChatbotConversationMessageDBModel(Base):
    __tablename__ = "chatbot_conversation_message"

    chatbot_conversation_message_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, nullable=False, autoincrement=True
    )

    chatbot_conversation_id: Mapped[int] = mapped_column(
        ForeignKey("chatbot_conversation.chatbot_conversation_id"),
        nullable=False,
    )

    role: Mapped[str] = mapped_column(VARCHAR(20), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)

    position: Mapped[int] = mapped_column(Integer, nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "chatbot_conversation_id", "position",
            name="unique_message_position_per_conversation",
        ),
    )


class CourseDBModel(Base):
    __tablename__ = 'course'
    
    course_id = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )
    title = mapped_column(String(50), nullable=False)
    description = mapped_column(String(250), nullable=False)
    created_at = mapped_column(DateTime(True), nullable=False)
    updated_at = mapped_column(
        DateTime(True), nullable=False,
        server_default=func.now(), onupdate=func.now(),
    )
    instructor_id: Mapped[int] = mapped_column(ForeignKey("account.account_id"))
    institution_id = mapped_column(ForeignKey("institution.institution_id"))
    
    instructor: Mapped['AccountDBModel'] = relationship(
        'AccountDBModel',
        back_populates='instructor_courses',
        
    )
    
    exercises: Mapped[List['ExerciseDBModel']] = relationship(
        'ExerciseDBModel', 
        uselist=True,
        back_populates='course',
        
    )
    
    students: Mapped[List['AccountDBModel']] = relationship(
        'AccountDBModel', 
        uselist=True, 
        back_populates="student_courses", 
        secondary=t_student_course_db_model,
        
    )
    
    lectures: Mapped[List['LectureDBModel']] = relationship(
        'LectureDBModel',
        uselist=True,
        back_populates='course'
    )
    
    institution: Mapped['InstitutionDBModel'] = relationship(
        'InstitutionDBModel',
        back_populates='courses',
    )


class DifficultyLevelDBModel(Base):
    __tablename__ = 'difficulty_level'
    
    difficulty_level_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    
    name = mapped_column(CITEXT, nullable=False, unique=True)
    
    exercise: Mapped[List['ExerciseDBModel']] = relationship(
        'ExerciseDBModel', uselist=True, back_populates='difficulty_level',
    )


class EducationLevelDBModel(Base):
    __tablename__ = "education_level"

    education_level_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )

    institution_id: Mapped[int] = mapped_column(
        ForeignKey("institution.institution_id")
    )

    name = mapped_column(CITEXT, nullable=False)

    account: Mapped[List["AccountDBModel"]] = relationship(
        "AccountDBModel", uselist=True, back_populates="education_level",
    )

    institution: Mapped["InstitutionDBModel"] = relationship(
        "InstitutionDBModel", back_populates="education_levels",
    )

    __table_args__ = (
        UniqueConstraint(
            "institution_id", "name",
            name="unique_education_level_per_institution",
        ),
    )


class ExerciseDBModel(Base):
    __tablename__ = 'exercise'
    
    exercise_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )
    course_id: Mapped[int] = mapped_column(
        ForeignKey("course.course_id"), nullable=False
    )
    title = mapped_column(String(30), nullable=False)
    exercise_given = mapped_column(Text, nullable=False)
    programming_language: Mapped[ProgrammingLanguage] = mapped_column(
        programming_language_pg_enum,
        nullable=False,
    )
    starter_code = mapped_column(JSONB, nullable=True)
    unit_tests = mapped_column(Text, nullable=False)
    proposed_solution = mapped_column(Text, nullable=False)
    created_at = mapped_column(DateTime(True), nullable=False)
    updated_at = mapped_column(
        DateTime(True), nullable=False,
        server_default=func.now(), onupdate=func.now(),
    )
    deadline = mapped_column(DateTime(True))
    difficulty_level_id: Mapped[int] = mapped_column(
        ForeignKey("difficulty_level.difficulty_level_id")
    )
    max_grade: Mapped[float] = mapped_column(Numeric(6, 2), nullable=False)
    simulator_id: Mapped[int | None] = mapped_column(
        ForeignKey("simulator.simulator_id"), nullable=True
    )
    
    
    difficulty_level: Mapped['DifficultyLevelDBModel'] = relationship(
        'DifficultyLevelDBModel', back_populates='exercise', 
    )
    
    simulator: Mapped['SimulatorDBModel'] = relationship(
        'SimulatorDBModel', back_populates='exercises', 
    )
    
    programming_concepts: Mapped[List['ProgrammingConceptDBModel']] = \
        relationship(
            'ProgrammingConceptDBModel',
            uselist=True, back_populates='exercises',
            secondary=t_exercise_concept_db_model,
            
        )
    
    chatbot_conversations: Mapped[List['ChatbotConversationDBModel']] = \
        relationship(
            'ChatbotConversationDBModel',
            uselist=True,
            back_populates='exercise',
            
        )
    
    course: Mapped['CourseDBModel'] = relationship(
        'CourseDBModel', back_populates='exercises', 
    )
    
    exercise_solutions: Mapped[List['ExerciseSolutionDBModel']] = \
        relationship('ExerciseSolutionDBModel', uselist=True, 
            back_populates='exercise', 
        )
    
    exercise_feedbacks: Mapped[List['ExerciseFeedbackDBModel']] = \
        relationship('ExerciseFeedbackDBModel', uselist=True, 
            back_populates='exercise', 
        )
    
    exercise_prerequisites = relationship(
        'ExerciseDBModel', uselist=True, secondary=t_exercise_prerequisite_exercise_db_model,
        primaryjoin=t_exercise_prerequisite_exercise_db_model.c.exercise_id == exercise_id,
        secondaryjoin=t_exercise_prerequisite_exercise_db_model.c.prerequisite_exercise_id == exercise_id,
    )
    
    lecture_prerequisites: Mapped[List['LectureDBModel']] = relationship(
        'LectureDBModel', uselist=True,
        secondary=t_lecture_prerequisite_exercise_db_model,
    )


class ExerciseSolutionDBModel(Base):
    __tablename__ = 'exercise_solution'
    
    exercise_solution_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )
    
    student_id: Mapped[int] = mapped_column(
        ForeignKey("account.account_id"), nullable=False
    )
    
    exercise_id: Mapped[int] = mapped_column(
        ForeignKey("exercise.exercise_id")
    )
    
    student_name: Mapped[str] = mapped_column(VARCHAR(100), nullable=False)
    
    submitted_on = mapped_column(DateTime(True), nullable=False)
    
    solution_content = mapped_column(Text, nullable=False)
    
    max_grade = mapped_column(Numeric(6, 2), nullable=True)
    current_grade = mapped_column(Numeric(6, 2), nullable=True)
    
    instructor_comments = mapped_column(Text, nullable=True)
    
    exercise: Mapped['ExerciseDBModel'] = relationship(
        'ExerciseDBModel', back_populates='exercise_solutions', 
        )
    
    exercise_status: Mapped[ExerciseStatus] = mapped_column(
        exercise_status_pg_enum,
        nullable=False,
    )
        
    student: Mapped['AccountDBModel'] = relationship(
        'AccountDBModel', back_populates='exercise_solutions', 
        )

    attempt_number: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "student_id", "exercise_id", "attempt_number",
            name="unique_attempt_per_student_per_exercise",
        ),
        Index(
            "ix_exercise_solution_latest_attempt",
            "student_id", "exercise_id", "submitted_on",
        ),
    )

class InstitutionDBModel(Base):
    __tablename__ = 'institution'
    
    institution_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )
    
    name = mapped_column(CITEXT, unique=True, nullable=False)
    
    accounts: Mapped[List['AccountDBModel']] = relationship(
        'AccountDBModel', uselist=True, back_populates='institution',
        
    )
    
    courses: Mapped['CourseDBModel'] = relationship(
        'CourseDBModel',
        uselist=True,
        back_populates='institution',
        
    )
    
    education_levels: Mapped[List['EducationLevelDBModel']] = relationship(
        'EducationLevelDBModel', uselist=True, back_populates='institution',
        
    )
    
    programming_concepts: Mapped[List['ProgrammingConceptDBModel']] = relationship(
        'ProgrammingConceptDBModel', uselist=True, back_populates="institution",
    )


class InstitutionAIConfigDBModel(Base):
    __tablename__ = 'institution_ai_config'

    institution_ai_config_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )

    institution_id: Mapped[int] = mapped_column(
        ForeignKey("institution.institution_id"),
        nullable=False
    )

    provider: Mapped[str] = mapped_column(String, nullable=False)

    model: Mapped[str] = mapped_column(String, nullable=False)

    api_key_encrypted: Mapped[str] = mapped_column(Text, nullable=False)

    __table_args__ = (
        UniqueConstraint(
            'institution_id',
            name='unique_ai_config_per_institution',
        ),
    )


class LectureDBModel(Base):
    __tablename__ = 'lecture'
    
    lecture_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )
    
    name = mapped_column(String(30), nullable=False)
    
    lecture_slides_uri = mapped_column(String(255), nullable=False)

    updated_at = mapped_column(
        DateTime(True), nullable=False,
        server_default=func.now(), onupdate=func.now(),
    )

    course_id: Mapped[int] = mapped_column(ForeignKey("course.course_id"))
    
    course: Mapped['CourseDBModel'] = relationship(
        'CourseDBModel', back_populates='lectures', 
    )


class ProgrammingConceptDBModel(Base):
    __tablename__ = 'programming_concept'
    
    programming_concept_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )
    
    name = mapped_column(CITEXT, nullable=False)
    
    institution_id = mapped_column(ForeignKey("institution.institution_id"))
    
    exercises: Mapped[List['ExerciseDBModel']] = relationship(
        'ExerciseDBModel', uselist=True,
        secondary=t_exercise_concept_db_model, 
        back_populates='programming_concepts',
        
    )
    
    concept_feedbacks: Mapped[List['ConceptFeedbackDBModel']] = relationship(
        back_populates='programming_concepts', 
    )
    
    institution: Mapped['InstitutionDBModel'] = relationship(
        'InstitutionDBModel', back_populates='programming_concepts',
        
    )
    
    __table_args__ = (
        UniqueConstraint('name', 'institution_id', name='unique_name_institutionId'),
    )


class RoleDBModel(Base):
    __tablename__ = "role"

    role_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )

    institution_id: Mapped[int] = mapped_column(ForeignKey("institution.institution_id"))

    name = mapped_column(CITEXT, nullable=False)

    accounts: Mapped[List["AccountDBModel"]] = relationship(
        "AccountDBModel", uselist=True, back_populates="role",
    )

    permissions: Mapped[List["RolePermissionDBModel"]] = relationship(
        "RolePermissionDBModel", uselist=True, cascade="all, delete-orphan"
    )

    __table_args__ = (
        UniqueConstraint(
            "institution_id", "name",
            name="unique_role_per_institution",
        ),
    )

class SimulatorDBModel(Base):
    __tablename__ = 'simulator'
    
    simulator_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )
    
    institution_id: Mapped[int] = mapped_column(
        ForeignKey("institution.institution_id"),
        nullable=False
    )
    
    name = mapped_column(String(50), nullable=False)
    
    app_code = mapped_column(Text, nullable=False)
    
    exercises: Mapped[List['ExerciseDBModel']] = relationship(
        'ExerciseDBModel', uselist=True, back_populates='simulator',
        
    )


class ExerciseFeedbackDBModel(Base):
    __tablename__ = 'exercise_feedback'
    
    exercise_feedback_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        primary_key=True,
        autoincrement=True
    )
    
    exercise_id: Mapped[int] = mapped_column(ForeignKey("exercise.exercise_id"))
    
    feedback_comment = mapped_column(VARCHAR(255))
    
    student_id: Mapped[int] = mapped_column(ForeignKey("account.account_id"))
    
    exercise: Mapped['ExerciseDBModel'] = relationship(
        'ExerciseDBModel', back_populates='exercise_feedbacks', 
    )
    
    programming_concept_feedbacks: Mapped[List['ConceptFeedbackDBModel']] = \
        relationship(
            'ConceptFeedbackDBModel', back_populates='exercise_feedback',
        )


class ForgotPasswordRequestDBModel(Base):
    __tablename__ = 'forgot_password_request'
    
    request_id: Mapped[str] = mapped_column(
        CHAR(64), nullable=False, primary_key=True, autoincrement=False
    )
    
    requested_at = mapped_column(DateTime(True), nullable=False)
    
    account_id: Mapped[int] = mapped_column(
        ForeignKey('account.account_id'), nullable=False
    )
    
    account: Mapped['AccountDBModel'] = relationship(
        'AccountDBModel', back_populates='forgot_password_request',
        uselist=False
    )