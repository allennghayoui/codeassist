# DB Model
from src.code_assistant.infrastructure.db_config import ExerciseDBModel

# Domain Entities
from src.code_assistant.domain.entities.exercise import Exercise
from src.code_assistant.domain.entities.starter_code import StarterCode

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter

# DB To Entity Converters
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    lecture_db_to_entity_converter import LectureDBToEntityConverter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    exercise_solution_db_to_entity_converter import \
        ExerciseSolutionDBToEntityConverter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    exercise_feedback_db_to_entity_converter import \
        ExerciseFeedbackDBToEntityConverter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    programming_concept_db_to_entity_converter import \
        ProgrammingConceptDBToEntityConverter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    simulator_db_to_entity_converter import \
        SimulatorDBToEntityConverter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    difficulty_level_db_to_entity_converter import \
        DifficultyLevelDBToEntityConverter


class ExerciseDBToEntityConverter(
        IDBToEntityConverter[ExerciseDBModel, Exercise]
    ):

    @staticmethod
    async def db_to_entity(db_model: ExerciseDBModel) -> Exercise:
        loaded_exercise_prerequisites = \
            await db_model.awaitable_attrs.exercise_prerequisites
        loaded_lecture_prerequisites = \
            await db_model.awaitable_attrs.lecture_prerequisites
        loaded_programming_concepts = \
            await db_model.awaitable_attrs.programming_concepts
        loaded_simulator = await db_model.awaitable_attrs.simulator

        return Exercise(
            exercise_id=db_model.exercise_id,
            course_id=db_model.course_id,
            title=db_model.title,
            programming_language=db_model.programming_language,
            exercise_given=db_model.exercise_given,
            starter_code=StarterCode(
                code=db_model.starter_code["code"],
                editable_lines=db_model.starter_code["editableLines"]
            ) if db_model.starter_code is not None else None,
            unit_tests=db_model.unit_tests,
            proposed_solution=db_model.proposed_solution,
            created_at=db_model.created_at,
            deadline=db_model.deadline,
            max_grade=db_model.max_grade,
            difficulty_level_id=db_model.difficulty_level_id,
            simulator_id=db_model.simulator_id,
            exercise_solutions=[
                await ExerciseSolutionDBToEntityConverter.db_to_entity(
                    exercise_solution
                ) for exercise_solution in await db_model.awaitable_attrs.exercise_solutions
            ],
            difficulty_level=await DifficultyLevelDBToEntityConverter.db_to_entity(
                await db_model.awaitable_attrs.difficulty_level
            ),
            exercise_feedbacks=[
                await ExerciseFeedbackDBToEntityConverter.db_to_entity(
                    exercise_feedback
                )
                for exercise_feedback in await db_model.awaitable_attrs.exercise_feedbacks
            ],
            programming_concepts=frozenset([
                await ProgrammingConceptDBToEntityConverter.db_to_entity(
                    programming_concept
                ) for programming_concept in loaded_programming_concepts
            ]),
            simulator=await SimulatorDBToEntityConverter.db_to_entity(
                loaded_simulator
            ) if loaded_simulator is not None else None,
            exercise_prerequisites=frozenset([
                await ExerciseDBToEntityConverter.db_to_entity(
                    exercise
                ) for exercise in loaded_exercise_prerequisites
            ]),
            lecture_prerequisites=frozenset([
                await LectureDBToEntityConverter.db_to_entity(
                    lecture
                ) for lecture in loaded_lecture_prerequisites
            ]),
            exercise_prerequisites_ids=frozenset(
                exercise.exercise_id for exercise in loaded_exercise_prerequisites
            ),
            lecture_prerequisites_ids=frozenset(
                lecture.lecture_id for lecture in loaded_lecture_prerequisites
            )
        )
