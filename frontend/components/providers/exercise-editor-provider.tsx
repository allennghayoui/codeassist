'use client';

import { createContext, useRef, useContext } from 'react';

import { useStore } from 'zustand';

import {
	type ExerciseEditorStore,
	createExerciseEditorStore
} from '@/stores/exercise-editor-store';
import {
	DifficultyLevelType,
	ExerciseType,
	LectureType,
	ProgrammingConceptType,
	ProgrammingLanguageType,
	SimulatorType,
	StarterCodeType
} from '@/lib/types/entity-types';

export type ExerciseEditorStoreApi = ReturnType<
	typeof createExerciseEditorStore
>;

export const ExerciseEditorStoreContext = createContext<
	ExerciseEditorStoreApi | undefined
>(undefined);

export interface ExerciseEditorStoreProviderProps {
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
	children: React.ReactNode;
}

export const ExerciseEditorStoreProvider = ({
	title,
	programmingLanguage,
	programmingConcepts,
	difficultyLevel,
	createdAt,
	deadline,
	exerciseGiven,
	simulator,
	starterCode,
	unitTests,
	proposedSolution,
	lecturePrerequisites,
	exercisePrerequisites,
	children
}: ExerciseEditorStoreProviderProps) => {
	const storeRef = useRef<ExerciseEditorStoreApi>();

	if (!storeRef.current) {
		storeRef.current = createExerciseEditorStore({
			title: title,
			programmingLanguage: programmingLanguage,
			programmingConcepts: programmingConcepts,
			difficultyLevel: difficultyLevel,
			createdAt: createdAt,
			deadline: deadline,
			exerciseGiven: exerciseGiven,
			simulator: simulator,
			starterCode: starterCode,
			unitTests: unitTests,
			proposedSolution: proposedSolution,
			lecturePrerequisites: lecturePrerequisites,
			exercisePrerequisites: exercisePrerequisites
		});
	}

	return (
		<ExerciseEditorStoreContext.Provider value={storeRef.current}>
			{children}
		</ExerciseEditorStoreContext.Provider>
	);
};

export const useExerciseEditorStore = <T,>(
	selector: (store: ExerciseEditorStore) => T
): T => {
	const exerciseEditorStoreContext = useContext(ExerciseEditorStoreContext);

	if (!exerciseEditorStoreContext) {
		throw new Error(
			'useExerciseEditorStore must be used within ExerciseEditorStoreProvider'
		);
	}

	return useStore(exerciseEditorStoreContext, selector);
};
