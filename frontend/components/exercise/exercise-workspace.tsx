'use client';

import { useRef, useState } from 'react';

import { editor } from 'monaco-editor';

import StudentCodeEditor from '../code-editor/student-code-editor';

import type * as Monaco from 'monaco-editor/esm/vs/editor/editor.api';
import {
	EXERCISE_STATUS_ENUM,
	type ExerciseSolutionType,
	type ExerciseType,
	type SimulatorType
} from '@/lib/types/entity-types';
import StudentExerciseFeedbackDialog from '../feedback/student-exercise-feedback-dialog';
import { useExerciseSolutionStore } from '../providers/exercise-solution-provider';
import { runExerciseSolutionCode } from '@/app/(actions)/exercise-solution-actions';
import { toast } from 'sonner';
import ActionButton from '../action-button';
import { Button } from '../ui/button';
//@ts-ignore
import { constrainedEditor } from 'constrained-editor-plugin';
import { ConvertStringToNumberArray } from '@/lib/utils';
import SimulatorView from '../simulator/simulator-view';
import SimulatorProvider from '../simulator/simulator-provider';
import { SandpackLayout } from '@codesandbox/sandpack-react';

interface ExerciseWorkspaceProps {
	readOnly?: boolean;
	exercise: ExerciseType;
	simulator: SimulatorType | null;
	exerciseSolution: ExerciseSolutionType | null;
}

const ExerciseWorkspace = ({
	exercise,
	readOnly,
	simulator,
	exerciseSolution
}: ExerciseWorkspaceProps) => {
	const { modifiedSolutionCode, setCodeResult, codeResult } =
		useExerciseSolutionStore(state => state);

	let restrictions: object[] = [];

	const diffEditorRef = useRef<editor.IStandaloneDiffEditor | null>(null);
	const codeEditorRef = useRef<editor.IStandaloneCodeEditor | null>(null);

	const [showProposedSolution, setShowProposedSolution] = useState(false);
	const [showFeedbackDialog, setShowFeedbackDialog] = useState(false);
	const [isOutputOpen, setIsOutputOpen] = useState(false);
	const [runCount, setRunCount] = useState(0);

	const handleDiffEditorDidMount = (
		editor: editor.IStandaloneDiffEditor,
		monaco: typeof Monaco
	) => {
		diffEditorRef.current = editor;
	};

	const handleCodeEditorDidMount = (
		editor: editor.IStandaloneCodeEditor,
		monaco: typeof Monaco
	) => {
		codeEditorRef.current = editor;

		const model = editor.getModel();
		if (!model) return;

		const constrainedInstance = constrainedEditor(monaco);
		constrainedInstance.initializeIn(editor);

		if (
			exercise.starterCode?.editableLines &&
			!exerciseSolution?.submittedOn
		) {
			for (const editableLine of ConvertStringToNumberArray(
				exercise.starterCode.editableLines
			)) {
				restrictions.push({
					range: [editableLine, 1, editableLine + 1, 1],
					allowMultiline: true
				});
			}
		} else {
			restrictions.push({
				range: [1, 1, 1, 1],
				allowMultiline: true
			});
		}

		constrainedInstance.addRestrictionsTo(model, restrictions);
	};

	const handleRunExerciseSolution = async (formData: FormData) => {
		formData.set('solutionCode', modifiedSolutionCode as string);

		const result = await runExerciseSolutionCode(
			formData,
			exercise.exerciseId!
		);

		if (result?.error) {
			toast.error(result.error);
			return;
		}

		if (result.outcome) {
			setCodeResult({
				outcome: result.outcome,
				summary: result.summary,
				failures: result.failures,
				stdout: result.stdout,
				durationMs: result.durationMs
			});

			setIsOutputOpen(true);
			setRunCount(prevRunCount => prevRunCount + 1);
		}
	};

	const isSubmitted = !(
		exerciseSolution?.exerciseStatus !== EXERCISE_STATUS_ENUM.GRADED &&
		exerciseSolution?.exerciseStatus !== EXERCISE_STATUS_ENUM.SUBMITTED
	);

	let codeToShow;

	if (exerciseSolution?.submittedOn) {
		codeToShow = showProposedSolution
			? exercise.proposedSolution
			: exerciseSolution.exerciseSolutionContent;
	} else {
		codeToShow = exercise.starterCode?.code;
	}

	const showSubmitButton =
		!readOnly &&
		!isSubmitted &&
		runCount > 0 &&
		codeResult?.outcome.toUpperCase() === 'PASSED';

	const showProposedSolutionButton =
		readOnly && exerciseSolution?.exerciseStatus === 'GRADED';

	return (
		<>
			<StudentExerciseFeedbackDialog
				open={showFeedbackDialog}
				programmingConcepts={exercise.programmingConcepts}
			/>
			<div className="flex flex-col items-start gap-4">
				<StudentCodeEditor
					className="border-2 border-black shadow-2xl"
					readOnly={readOnly}
					height={500}
					width={1000}
					code={codeToShow}
					isOutputOpen={isOutputOpen}
					setIsOutputOpen={setIsOutputOpen}
					handleDiffEditorDidMount={handleDiffEditorDidMount}
					handleCodeEditorDidMount={handleCodeEditorDidMount}
				/>

				{simulator && simulator.appCode && (
					<div className="h-[30rem] w-[62.5rem]">
						<SimulatorProvider
							appCode={simulator.appCode}
							autoRun={true}
						>
							<SandpackLayout className="h-full">
								<SimulatorView />
							</SandpackLayout>
						</SimulatorProvider>
					</div>
				)}

				<div className="mx-auto flex gap-8">
					<form
						date-testid="runCodeForm"
						id="runCodeForm"
						action={handleRunExerciseSolution}
					>
						<ActionButton
							text={'Run'}
							formId={'runCodeForm'}
							disabledText={'Running...'}
						/>
					</form>

					{showSubmitButton && (
						<Button
							className="w-40"
							onClick={() => setShowFeedbackDialog(true)}
						>
							Submit
						</Button>
					)}

					{showProposedSolutionButton && (
						<Button
							onClick={() =>
								setShowProposedSolution(prevState => !prevState)
							}
						>
							Show Proposed Solution
						</Button>
					)}
				</div>
			</div>
		</>
	);
};

export default ExerciseWorkspace;
