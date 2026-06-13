import unittest
from unittest.mock import AsyncMock, MagicMock, patch
from datetime import datetime

from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.exercise_repository import ExerciseRepository
from src.code_assistant.infrastructure.db_config import (
    ExerciseDBModel, LectureDBModel,
)

from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage
from src.code_assistant.domain.entities.exercise import Exercise
from src.code_assistant.domain.entities.starter_code import StarterCode
from src.code_assistant.domain.entities.programming_concept import \
    ProgrammingConcept


CONVERTER_TARGET = (
    "src.code_assistant.infrastructure.repositories."
    "sqlalchemy_postgresql_repository.exercise_repository."
    "ExerciseDBToEntityConverter.db_to_entity"
)


class _ExerciseRepoMappingBase(unittest.IsolatedAsyncioTestCase):

    def setUp(self):
        # Distinct sentinels the mocked lookups will return, so identity
        # assertions prove the right row reached the right relationship.
        self.existing_concept = MagicMock(name="existing_concept")
        self.existing_lecture = MagicMock(name="existing_lecture")
        self.existing_prereq_exercise = MagicMock(name="existing_prereq_exercise")

    def _session(self, scalar_results):
        db = MagicMock()
        db.add = MagicMock()
        db.commit = AsyncMock()
        db.rollback = AsyncMock()

        results = []
        for value in scalar_results:
            result = MagicMock()
            result.scalar.return_value = value
            result.scalar_one.return_value = value
            result.scalar_one_or_none.return_value = value
            results.append(result)
        db.execute = AsyncMock(side_effect=results)
        return db

    def _write_exercise(self, *, with_simulator: bool = True,
            exercise_id: int | None = None) -> Exercise:
        return Exercise(
            exercise_id=exercise_id,
            course_id=5,
            title="Loops 101",
            programming_language=ProgrammingLanguage.PYTHON.value,
            exercise_given="Write a loop",
            unit_tests="assert solve() == 6",
            proposed_solution="for i in range(3): total += i",
            created_at=datetime(2026, 5, 28, 12, 0),
            deadline=datetime(2026, 6, 1, 12, 0),
            max_grade=100.0,
            starter_code=StarterCode(code="# start here", editable_lines="2,3"),
            difficulty_level_id=3,
            simulator_id=7 if with_simulator else None,
            programming_concepts=frozenset(
                {ProgrammingConcept(institution_id=1, name="loops")}
            ),
            lecture_prerequisites_ids=frozenset({10}),
            exercise_prerequisites_ids=frozenset({20}),
        )

    def _assert_common_scalars(self, model: ExerciseDBModel):
        self.assertEqual(model.title, "Loops 101")
        self.assertEqual(model.programming_language, ProgrammingLanguage.PYTHON.value)
        self.assertEqual(model.exercise_given, "Write a loop")
        self.assertEqual(model.unit_tests, "assert solve() == 6")
        self.assertEqual(model.proposed_solution, "for i in range(3): total += i")
        self.assertEqual(model.created_at, datetime(2026, 5, 28, 12, 0))
        self.assertEqual(model.deadline, datetime(2026, 6, 1, 12, 0))
        self.assertEqual(model.max_grade, 100.0)
        self.assertEqual(model.difficulty_level_id, 3)
        # starter_code serialized into the exact JSON shape the read path expects.
        self.assertEqual(
            model.starter_code, {"code": "# start here", "editableLines": "2,3"}
        )
        self.assertEqual(model.programming_concepts, [self.existing_concept])
        self.assertEqual(model.lecture_prerequisites, [self.existing_lecture])
        self.assertEqual(
            model.exercise_prerequisites, [self.existing_prereq_exercise]
        )


class TestCreateExerciseMapping(_ExerciseRepoMappingBase):

    async def test_builds_exercise_dbmodel_with_correct_field_mapping(self):
        db = self._session([
            self.existing_concept, self.existing_lecture,
            self.existing_prereq_exercise,
        ])
        repo = ExerciseRepository(db)

        with patch(CONVERTER_TARGET, new=AsyncMock(return_value="ENTITY")) as conv:
            result = await repo.create_exercise(exercise=self._write_exercise())

        db.add.assert_called_once()
        added = db.add.call_args.args[0]
        self.assertIsInstance(added, ExerciseDBModel)
        self._assert_common_scalars(added)
        self.assertEqual(added.course_id, 5)
        # Regression guard: simulator link must be persisted on create.
        self.assertEqual(added.simulator_id, 7)

        db.commit.assert_awaited_once()
        conv.assert_awaited_once_with(added)
        self.assertEqual(result, "ENTITY")

    async def test_simulator_id_is_none_when_no_simulator(self):
        db = self._session([
            self.existing_concept, self.existing_lecture,
            self.existing_prereq_exercise,
        ])
        repo = ExerciseRepository(db)

        with patch(CONVERTER_TARGET, new=AsyncMock(return_value="ENTITY")):
            await repo.create_exercise(
                exercise=self._write_exercise(with_simulator=False)
            )

        added = db.add.call_args.args[0]
        self.assertIsNone(added.simulator_id)

    async def test_prerequisites_queried_on_correct_tables(self):
        db = self._session([
            self.existing_concept, self.existing_lecture,
            self.existing_prereq_exercise,
        ])
        repo = ExerciseRepository(db)

        with patch(CONVERTER_TARGET, new=AsyncMock(return_value="ENTITY")):
            await repo.create_exercise(exercise=self._write_exercise())

        # execute() call order: [0] concept, [1] lecture prereq, [2] exercise prereq.
        calls = db.execute.call_args_list
        lecture_query = calls[1].args[0]
        exercise_query = calls[2].args[0]
        self.assertIs(
            lecture_query.column_descriptions[0]["entity"], LectureDBModel
        )
        # Regression guard: exercise prereqs must be looked up on ExerciseDBModel.
        self.assertIs(
            exercise_query.column_descriptions[0]["entity"], ExerciseDBModel
        )


class TestUpdateExerciseMapping(_ExerciseRepoMappingBase):

    async def test_mutates_existing_record_with_correct_field_mapping(self):
        target = ExerciseDBModel()
        db = self._session([
            self.existing_concept, self.existing_lecture,
            self.existing_prereq_exercise, target,
        ])
        repo = ExerciseRepository(db)

        with patch(CONVERTER_TARGET, new=AsyncMock(return_value="ENTITY")) as conv:
            result = await repo.update_exercise(
                exercise=self._write_exercise(exercise_id=42)
            )

        self._assert_common_scalars(target)
        self.assertEqual(target.simulator_id, 7)

        db.commit.assert_awaited_once()
        conv.assert_awaited_once_with(target)
        self.assertEqual(result, "ENTITY")

    async def test_simulator_id_is_none_when_no_simulator(self):
        target = ExerciseDBModel()
        db = self._session([
            self.existing_concept, self.existing_lecture,
            self.existing_prereq_exercise, target,
        ])
        repo = ExerciseRepository(db)

        with patch(CONVERTER_TARGET, new=AsyncMock(return_value="ENTITY")):
            await repo.update_exercise(
                exercise=self._write_exercise(with_simulator=False, exercise_id=42)
            )

        self.assertIsNone(target.simulator_id)


if __name__ == "__main__":
    unittest.main()
