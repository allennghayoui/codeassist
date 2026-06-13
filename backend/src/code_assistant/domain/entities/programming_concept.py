from typing import List

from src.code_assistant.domain.entities.programming_concept_feedback import\
    ProgrammingConceptFeedback

from src.code_assistant.domain.exceptions import MissingInformation


class ProgrammingConcept:

    def __init__(self, name: str, institution_id: int,
            programming_concept_id: int | None = None,
            programming_concept_feedbacks: List[ProgrammingConceptFeedback] | None = None,
        ):

        missing = [
            field_name for field_name, value in (
                ("name", name),
                ("institution_id", institution_id),
            ) if value is None
        ]
        if missing:
            raise MissingInformation(
                "ProgrammingConcept missing required field(s): "
                + ", ".join(missing)
            )

        self._institution_id = institution_id
        self._name = name
        self._programming_concept_id = programming_concept_id
        self._programming_concept_feedbacks = programming_concept_feedbacks


    @classmethod
    def construct_by_name_and_institution_id(cls, name: str, institution_id: int):
        return cls(name=name, institution_id=institution_id)


    @property
    def programming_concept_id(self) -> int | None:
        return self._programming_concept_id


    @property
    def institution_id(self) -> int:
        return self._institution_id


    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, new_name: str):
        self._name = new_name


    @property
    def programming_concept_feedbacks(self) -> List[ProgrammingConceptFeedback] | None:
        return self._programming_concept_feedbacks
    @programming_concept_feedbacks.setter
    def programming_concept_feedbacks(self,
            new_programming_concept_feedbacks: List[ProgrammingConceptFeedback]
        ):
        self._programming_concept_feedbacks = new_programming_concept_feedbacks


    def __hash__(self):
        return hash((
            self._programming_concept_id,
            self._name,
            self._institution_id,
        ))
