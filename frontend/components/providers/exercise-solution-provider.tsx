'use client';

import { createContext, useRef, useContext } from 'react';

import { useStore } from 'zustand';

import {
	CodeResultType,
	type ExerciseSolutionStore,
	createExerciseSolutionStore
} from '@/stores/exercise-solution-store';

export type ExerciseSolutionStoreApi = ReturnType<
	typeof createExerciseSolutionStore
>;

export const ExerciseSolutionStoreContext = createContext<
	ExerciseSolutionStoreApi | undefined
>(undefined);

export interface ExericseSolutionStoreProviderProps {
	initialModifiedSolutionCode?: string;
	initialCodeResult?: CodeResultType;
	children: React.ReactNode;
}

export const ExerciseSolutionStoreProvider = ({
	initialModifiedSolutionCode,
	initialCodeResult,
	children
}: ExericseSolutionStoreProviderProps) => {
	const storeRef = useRef<ExerciseSolutionStoreApi>();

	if (!storeRef.current) {
		storeRef.current = createExerciseSolutionStore({
			modifiedSolutionCode: initialModifiedSolutionCode,
			codeResult: initialCodeResult
		});
	}

	return (
		<ExerciseSolutionStoreContext.Provider value={storeRef.current}>
			{children}
		</ExerciseSolutionStoreContext.Provider>
	);
};

export const useExerciseSolutionStore = <T,>(
	selector: (store: ExerciseSolutionStore) => T
): T => {
	const exerciseSolutionStoreContext = useContext(
		ExerciseSolutionStoreContext
	);

	if (!exerciseSolutionStoreContext) {
		throw new Error(
			'useExerciseSolutionStore must be used within ExerciseSolutionStoreProvider'
		);
	}

	return useStore(exerciseSolutionStoreContext, selector);
};
