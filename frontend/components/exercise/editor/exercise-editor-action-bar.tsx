'use client';

import { deleteExercise, saveExercise } from '@/app/(actions)/exercise-actions';
import ActionButton from '@/components/action-button';
import { useExerciseEditorStore } from '@/components/providers/exercise-editor-provider';
import { checkEditableLineRange } from '@/lib/utils';
import { toast } from 'sonner';

interface ExerciseEditorActionBarProps {
	exerciseId?: number;
	courseURI: string;
	starterCodeLineCount?: number;
}

const ExerciseEditorActionBar = ({
	exerciseId,
	courseURI,
	starterCodeLineCount
}: ExerciseEditorActionBarProps) => {
	const {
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
		exercisePrerequisites
	} = useExerciseEditorStore(state => state);

	return (
		<div className="fixed bottom-10 right-10 z-20 flex flex-col gap-4">
			<form
				id="saveExerciseForm"
				action={async formData => {
					if (
						!exerciseGiven ||
						exerciseGiven?.replaceAll(' ', '').replaceAll('\n', '')
							.length === 0 ||
						unitTests?.replaceAll(' ', '').replaceAll('\n', '')
							.length === 0 ||
						programmingConcepts.length === 0
					) {
						toast.error('Please fill out all required fields');
						return;
					}

					formData.set('title', title);
					formData.set('programmingLanguage', programmingLanguage);

					if (
						!checkEditableLineRange(
							starterCode?.editableLines,
							starterCodeLineCount
						)
					) {
						toast.error(
							"Editable line number cannot be greater than the last line's number."
						);
						return;
					}

					if (deadline) {
						formData.set('deadline', deadline);
					}

					formData.set(
						'programmingConcepts',
						JSON.stringify(
							programmingConcepts.map(concept => concept.name)
						)
					);
					formData.set(
						'difficultyLevelId',
						difficultyLevel.difficultyLevelId.toString()
					);
					formData.set('createdAt', (createdAt as string) ?? null);
					formData.set('exerciseGiven', exerciseGiven as string);
					formData.set(
						'simulatorId',
						JSON.stringify(
							simulator?.simulatorId
								? simulator?.simulatorId
								: null
						)
					);
					formData.set('starterCode', JSON.stringify(starterCode));
					formData.set('unitTests', unitTests as string);
					formData.set(
						'proposedSolution',
						proposedSolution as string
					);

					if (lecturePrerequisites) {
						formData.set(
							'lecturePrerequisitesIds',
							JSON.stringify(
								lecturePrerequisites?.map(
									lecture => lecture.lectureId
								)
							)
						);
					}

					if (exercisePrerequisites) {
						formData.set(
							'exercisePrerequisitesIds',
							JSON.stringify(
								exercisePrerequisites?.map(
									exercise => exercise.exerciseId
								)
							)
						);
					}

					const result = await saveExercise(
						formData,
						courseURI,
						exerciseId
					);

					if (result?.error) {
						toast.error(result.error);
						return;
					}
					toast.success(result.message);
				}}
			>
				<ActionButton
					text="Save"
					formId="saveExerciseForm"
					disabledText="Saving..."
				/>
			</form>
			{exerciseId && (
				<form
					id="deleteExerciseForm"
					action={async () => {
						const result = await deleteExercise(
							exerciseId,
							courseURI
						);

						if (!result.error) {
							toast.success('Saved successfully!');
						} else {
							toast.error(result.error.toString());
						}
					}}
				>
					<ActionButton
						text="Delete"
						formId="deleteExerciseForm"
						disabledText="Deleting..."
						askForConfirmation
					/>
				</form>
			)}
		</div>
	);
};

export default ExerciseEditorActionBar;
