'use client';

import { useState } from 'react';

import ExerciseWorkspace from '@/components/exercise/exercise-workspace';

import type {
	ExerciseType,
	SimulatorType,
	ExerciseSolutionType
} from '@/lib/types/entity-types';
import InstructorComments from '@/components/exercise-solution/instructor-comments';
import ExerciseMetadata from '@/components/exercise/exercise-metadata';
import ActionButton from '@/components/action-button';
import { gradeExerciseSolution } from '@/app/(actions)/exercise-solution-actions';
import { Input } from '../ui/input';
import { toast } from 'sonner';
import { useParams } from 'next/navigation';
import { DATE_FORMAT_ENUM } from '@/lib/utils';
import FormattedDate from '../formatted-date';

interface ExerciseSolutionGradingProps {
	exercise: ExerciseType;
	simulator: SimulatorType | null;
	exerciseSolution: ExerciseSolutionType;
}

const ExerciseSolutionGrading = ({
	exercise,
	simulator,
	exerciseSolution
}: ExerciseSolutionGradingProps) => {
	const params: { courseURI: string; exerciseURI: string } = useParams();

	const [instructorComments, setInstructorComments] = useState<
		string | undefined
	>(exerciseSolution.instructorComments);

	const handleSave = async (formData: FormData) => {
		const currentGrade = formData.get('currentGrade') as string;

		if (currentGrade.length > 3) {
			toast.error('Grade cannot exceed the 3 character limit');
			return;
		}

		if (parseFloat(currentGrade) > exercise.maxGrade) {
			toast.error('Grade cannot be greater than the maximum grade');
			return;
		}

		formData.set('instructorComments', instructorComments as string);
		formData.set('courseURI', params.courseURI);
		formData.set('exerciseURI', params.exerciseURI);

		const result = await gradeExerciseSolution(
			formData,
			exerciseSolution.exerciseSolutionId!,
			exercise.exerciseId!
		);

		if (result?.error) {
			toast.error(result.error);
			return;
		}
	};

	return (
		<>
			<div className="relative flex size-full gap-10">
				<div className="sticky top-0 h-fit w-80">
					<fieldset className="flex flex-col items-start gap-6 rounded-lg border-2 border-border p-4 text-foreground">
						<legend className="-ml-1 px-1 text-lg font-bold">
							Student Information
						</legend>
						<form
							className="w-full"
							action={handleSave}
							id="saveExerciseSolutionGradingForm"
						>
							<div className="flex flex-col items-start gap-8">
								<div className="flex flex-col items-start gap-4">
									<div className="flex flex-col items-start gap-1">
										<label className="font-semibold">
											Name
										</label>
										<h3 className="text-xl font-bold">
											{exerciseSolution.studentName}
										</h3>
									</div>

									<div className="flex flex-col items-start gap-1">
										<label className="font-semibold">
											Submitted On
										</label>
										<h3 className="text-xl font-bold">
											<FormattedDate
												date={
													exerciseSolution.submittedOn
												}
												format={
													DATE_FORMAT_ENUM.DD_MM_YYYY_hh_mm_A
												}
											/>
										</h3>
									</div>

									<div className="flex w-full flex-col items-start gap-1">
										<label className="font-semibold">
											Grade
										</label>
										<div className="flex w-full items-center gap-2 text-xl font-semibold">
											<Input
												form="saveExerciseSolutionGradingForm"
												className="w-16 bg-white text-center text-xl"
												defaultValue={
													exerciseSolution?.currentGrade
												}
												step="any"
												max={exerciseSolution.maxGrade}
												min={0}
												type="number"
												name="currentGrade"
												required
											/>
											<p className="flex items-center gap-2">
												<span>/</span>
												{exercise?.maxGrade}
											</p>
										</div>
									</div>
								</div>

								<div className="flex w-full flex-col items-center">
									<ActionButton
										text="Save"
										disabledText="Saving..."
										formId="saveExerciseSolutionGradingForm"
									/>
								</div>
							</div>
						</form>
					</fieldset>
				</div>

				<div className="flex size-full flex-col items-center overflow-y-auto">
					<div className="flex w-[1000px] flex-col items-start gap-20">
						<div className="flex h-full flex-col gap-4">
							<ExerciseMetadata
								exercise={exercise}
								exerciseSolution={exerciseSolution}
							/>
							<div className="flex w-full items-center justify-between gap-32">
								{/* Exercise Solution with Code Editor and Simulator */}
								<ExerciseWorkspace
									readOnly={true}
									exercise={exercise}
									simulator={simulator}
									exerciseSolution={exerciseSolution}
								/>
							</div>
						</div>

						{exerciseSolution && (
							<div className="w-full">
								<InstructorComments
									readOnly={false}
									initialInstructorComments={
										instructorComments
									}
									onChange={content =>
										setInstructorComments(
											JSON.stringify(content)
										)
									}
								/>
							</div>
						)}
					</div>
				</div>
			</div>
		</>
	);
};

export default ExerciseSolutionGrading;
