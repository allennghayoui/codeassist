# DB Model
from src.code_assistant.infrastructure.db_config import ExerciseSolutionDBModel

# Domain Entity
from src.code_assistant.domain.entities.exercise_solution import ExerciseSolution

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter


class ExerciseSolutionDBToEntityConverter(
        IDBToEntityConverter[ExerciseSolutionDBModel, ExerciseSolution]
    ):

    @staticmethod
    async def db_to_entity(db_model: ExerciseSolutionDBModel) -> ExerciseSolution:
        return ExerciseSolution(
            exercise_solution_id=db_model.exercise_solution_id,
            student_id=db_model.student_id,
            exercise_id=db_model.exercise_id,
            student_name=db_model.student_name,
            submitted_on=db_model.submitted_on,
            exercise_solution_content=db_model.solution_content,
            exercise_status=db_model.exercise_status,
            attempt_number=db_model.attempt_number,
            current_grade=db_model.current_grade,
            max_grade=db_model.max_grade,
            instructor_comments=db_model.instructor_comments
        )
