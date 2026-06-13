import { createStore } from 'zustand';

export type TestFailure = {
	test: string;
	message: string;
};

export type TestSummary = {
	total: number;
	passed: number;
	failed: number;
	errored: number;
};

export type CodeResultType = {
	// PASSED | FAILED | ERROR | TIMEOUT | MEMORY_EXCEEDED | OUTPUT_LIMIT
	outcome: string;
	summary: TestSummary;
	failures: TestFailure[];
	stdout: string;
	durationMs: number | null;
};

export type ExerciseSolutionState = {
	modifiedSolutionCode?: string;
	codeResult?: CodeResultType;
};

export type ExerciseSolutionActions = {
	changeModifiedSolutionCode: (newModifiedCode?: string) => void;
	setCodeResult: (result: CodeResultType) => void;
};

export type ExerciseSolutionStore = ExerciseSolutionState &
	ExerciseSolutionActions;

export const defaultInitialState: ExerciseSolutionState = {
	modifiedSolutionCode: '',
	codeResult: {
		outcome: '',
		summary: { total: 0, passed: 0, failed: 0, errored: 0 },
		failures: [],
		stdout: '',
		durationMs: null
	}
};

export const createExerciseSolutionStore = (
	initState: ExerciseSolutionState = defaultInitialState
) => {
	return createStore<ExerciseSolutionStore>()(set => ({
		...initState,
		changeModifiedSolutionCode: newModifiedCode =>
			set(state => ({ modifiedSolutionCode: newModifiedCode })),
		setCodeResult: result => set(state => ({ codeResult: result }))
	}));
};
