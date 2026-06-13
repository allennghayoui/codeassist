import {
	DifficultyLevelType,
	ExerciseType,
	LectureType,
	PROGRAMMING_LANGUAGE_ENUM,
	ProgrammingConceptType,
	ProgrammingLanguageType,
	SimulatorType,
	StarterCodeType
} from '@/lib/types/entity-types';

import { createStore } from 'zustand';

export type ExerciseEditorState = {
	title: string;
	programmingLanguage: ProgrammingLanguageType;
	programmingConcepts: ProgrammingConceptType[];
	difficultyLevel: DifficultyLevelType;
	createdAt?: string;
	deadline?: string;
	exerciseGiven?: string;
	simulator?: SimulatorType;
	starterCode?: StarterCodeType;
	unitTests?: string;
	proposedSolution?: string;
	lecturePrerequisites: LectureType[];
	exercisePrerequisites: ExerciseType[];
};

export type ExerciseEditorActions = {
	setTitle: (title: string) => void;
	setProgrammingLanguage: (
		programmingLanguage: ProgrammingLanguageType
	) => void;
	addProgrammingConcept: (conceptName: string) => void;
	removeProgrammingConcept: (conceptName: string) => void;
	setDifficultyLevel: (difficultyLevel: DifficultyLevelType) => void;
	setDeadline: (deadline: string) => void;
	setExerciseGiven: (exerciseGiven: string) => void;
	setSimulator: (simulator?: SimulatorType) => void;
	setCode: (code?: string) => void;
	setEditableLines: (editableLines: string) => void;
	setUnitTests: (unitTests?: string) => void;
	setProposedSolution: (proposedSolution?: string) => void;
	addLecturePrerequisite: (lecture: LectureType) => void;
	removeLecturePrerequisite: (lectureId: number) => void;
	addExercisePrerequisite: (exercise: ExerciseType) => void;
	removeExercisePrerequisite: (exerciseId: number) => void;
};

export type ExerciseEditorStore = ExerciseEditorState & ExerciseEditorActions;

const initialStarterCode = `class Solution:
    def function_name(self, parameter1, parameter2):
        ### STUDENT CODE DELIMITER ###
        
        ### STUDENT CODE DELIMITER ###
        return return_value
`;

export const defaultInitialState: ExerciseEditorState = {
	title: '',
	programmingLanguage: PROGRAMMING_LANGUAGE_ENUM.PYTHON,
	programmingConcepts: [],
	difficultyLevel: { name: 'EASY', difficultyLevelId: 1 },
	createdAt: undefined,
	deadline: undefined,
	exerciseGiven: undefined,
	simulator: undefined,
	starterCode: { code: initialStarterCode, editableLines: undefined },
	unitTests: `import unittest

class TestSolution(unittest.TestCase):
    def test_solution(self):
        solution = Solution()


if __name__ == "__main__":
    loaded_test = unittest.TestLoader().loadTestsFromTestCase(TestSolution)
    
    result = unittest.TextTestRunner().run(loaded_test)`,
	proposedSolution: undefined,
	lecturePrerequisites: [],
	exercisePrerequisites: []
};

export const createExerciseEditorStore = (
	initState: ExerciseEditorState = defaultInitialState
) => {
	return createStore<ExerciseEditorStore>()(set => ({
		...initState,
		setTitle: title => set(state => ({ title: title })),
		setProgrammingLanguage: programmingLanguage =>
			set(state => ({ programmingLanguage: programmingLanguage })),
		addProgrammingConcept: conceptName =>
			set(state => ({
				programmingConcepts: [
					...state.programmingConcepts,
					{ name: conceptName }
				]
			})),
		removeProgrammingConcept: conceptName =>
			set(state => ({
				programmingConcepts: state.programmingConcepts.filter(
					concept =>
						concept.name.toUpperCase() !== conceptName.toUpperCase()
				)
			})),
		setDifficultyLevel: difficultyLevel =>
			set(state => ({ difficultyLevel: difficultyLevel })),
		setDeadline: newDeadline => set(state => ({ deadline: newDeadline })),
		setExerciseGiven: exerciseGiven =>
			set(state => ({ exerciseGiven: exerciseGiven })),
		setSimulator: simulator => set(state => ({ simulator: simulator })),
		setCode: code =>
			set(state => ({
				starterCode: { ...state.starterCode, code: code }
			})),
		setEditableLines: editableLines =>
			set(state => ({
				starterCode: {
					...state.starterCode,
					editableLines: editableLines
				}
			})),
		setUnitTests: unitTests => set(state => ({ unitTests: unitTests })),
		setProposedSolution: proposedSolution =>
			set(state => ({ proposedSolution: proposedSolution })),
		addLecturePrerequisite: lecture =>
			set(state => ({
				lecturePrerequisites: [...state.lecturePrerequisites, lecture]
			})),
		removeLecturePrerequisite: lectureId =>
			set(state => ({
				lecturePrerequisites: state.lecturePrerequisites?.filter(
					lecture => lecture.lectureId !== lectureId
				)
			})),
		addExercisePrerequisite: exercise =>
			set(state => ({
				exercisePrerequisites: [
					...state.exercisePrerequisites,
					exercise
				]
			})),
		removeExercisePrerequisite: exerciseId =>
			set(state => ({
				exercisePrerequisites: state.exercisePrerequisites?.filter(
					exercise => exercise.exerciseId !== exerciseId
				)
			}))
	}));
};
