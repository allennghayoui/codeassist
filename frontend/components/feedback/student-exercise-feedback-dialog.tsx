import {
	ProgrammingConceptFeedbackType,
	ProgrammingConceptType
} from '@/lib/types/entity-types';
import ActionButton from '../action-button';
import {
	Dialog,
	DialogContent,
	DialogDescription,
	DialogHeader,
	DialogTitle
} from '../ui/dialog';
import { Textarea } from '../ui/textarea';
import CharacterCounter from '../character-counter';
import { useState } from 'react';
import { submitExerciseFeedback } from '@/app/(actions)/exercise-feedback-actions';
import { useParams, useRouter } from 'next/navigation';
import { toast } from 'sonner';

import ProgrammingConceptsFeedbackTable from './programming-concepts-feedback-table';
import { useExerciseSolutionStore } from '../providers/exercise-solution-provider';
import { submitExerciseSolution } from '@/app/(actions)/exercise-solution-actions';

interface StudentExerciseFeedbackDialogProps {
	open: boolean;
	programmingConcepts: ProgrammingConceptType[];
}

const StudentExerciseFeedbackDialog = ({
	open,
	programmingConcepts
}: StudentExerciseFeedbackDialogProps) => {
	const params: { courseURI: string; exerciseURI: string } = useParams();
	const router = useRouter();

	const OVERALL_EXERCISE_FEEDBACK_MAX_LENGTH = 255;

	const { modifiedSolutionCode } = useExerciseSolutionStore(state => state);

	const [isSubmitted, setIsSubmitted] = useState(false);
	const [characterCount, setCharacterCount] = useState<number | undefined>(0);
	const [conceptFeedbacks, setConceptFeedbacks] = useState<
		ProgrammingConceptFeedbackType[]
	>([]);

	return (
		<Dialog open={open}>
			<DialogContent className="w-fit">
				<DialogHeader>
					<DialogTitle>Exercise Feedback</DialogTitle>
					<DialogDescription>
						Please provide feedback on the exercise you completed.
					</DialogDescription>
				</DialogHeader>

				<form
					id="submitExerciseFeedbackForm"
					className="flex flex-col items-center gap-10 overflow-y-auto"
					action={async formData => {
						formData.set(
							'conceptFeedbacks',
							JSON.stringify(conceptFeedbacks)
						);

						formData.set('courseURI', params.courseURI);
						formData.set('exerciseURI', params.exerciseURI);

						formData.set(
							'solutionCode',
							modifiedSolutionCode as string
						);

						const submitExerciseFeedbackResult =
							await submitExerciseFeedback(formData);

						if (submitExerciseFeedbackResult?.error) {
							toast.error(submitExerciseFeedbackResult.error);
							return;
						}

						const submitExerciseSolutionResult =
							await submitExerciseSolution(formData);

						if (submitExerciseSolutionResult?.error) {
							toast.error(submitExerciseSolutionResult.error);
							return;
						}

						setIsSubmitted(true);

						toast.success('Submitted successfully', {
							description:
								'You will be redirected in about 2 seconds'
						});

						setTimeout(async () => {
							router.push(`/courses/${params.courseURI}`);
						}, 2000);
					}}
				>
					<div className="flex w-full flex-col items-start gap-2">
						<label className="text-lg font-semibold">
							How difficult were each of the following concepts
						</label>
						<ProgrammingConceptsFeedbackTable
							programmingConcepts={programmingConcepts}
							setConceptFeedbacks={setConceptFeedbacks}
						/>
					</div>

					<div className="relative flex w-full flex-col items-start">
						<label className="text-lg font-semibold">
							Overall Exercise Feedback
						</label>
						<Textarea
							defaultValue={''}
							onChange={event =>
								setCharacterCount(event.target.value.length)
							}
							name="exerciseFeedback"
							required
							placeholder="Write more about this exercise..."
							maxLength={OVERALL_EXERCISE_FEEDBACK_MAX_LENGTH}
							form="submitExerciseFeedbackForm"
							className="hidden-scrollbar min-h-32 min-w-[40rem] resize-none border-none bg-white text-base font-semibold focus:outline-none"
						/>
						<CharacterCounter
							currentCharacterCount={characterCount}
							maxCharacterCount={
								OVERALL_EXERCISE_FEEDBACK_MAX_LENGTH
							}
						/>
					</div>

					<ActionButton
						disabled={isSubmitted}
						text={'Submit'}
						disabledText={'Submitting...'}
						formId={'submitExerciseFeedbackForm'}
					/>
				</form>
			</DialogContent>
		</Dialog>
	);
};

export default StudentExerciseFeedbackDialog;
