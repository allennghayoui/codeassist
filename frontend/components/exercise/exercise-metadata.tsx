'use client';

import type {
	ExerciseSolutionType,
	ExerciseType
} from '@/lib/types/entity-types';
import ExerciseStatusBadge from './exercise-status-badge';
import ExerciseGiven from './exercise-given';
import DifficultyLevelBadge from './difficulty-level-badge';
import ProgrammingConceptBadge from './programming-concept-badge';
import { DATE_FORMAT_ENUM } from '@/lib/utils';
import FormattedDate from '../formatted-date';

interface ExerciseMetadataProps {
	exercise: ExerciseType;
	exerciseSolution: ExerciseSolutionType | null;
}

const ExerciseMetadata = ({
	exercise,
	exerciseSolution
}: ExerciseMetadataProps) => {
	console.log(exercise.deadline);
	return (
		<div
			id="exercise-information"
			className="flex w-[60rem] flex-col items-start gap-8"
		>
			<div className="flex w-full items-center justify-between">
				<DifficultyLevelBadge
					difficultyLevel={exercise.difficultyLevel}
				/>
				<div className="flex items-end gap-2">
					<p className="font-semibold">Concepts:</p>
					<ul className="flex max-w-80 flex-wrap items-center gap-2">
						{exercise.programmingConcepts.map(concept => (
							<ProgrammingConceptBadge
								conceptName={concept.name}
								key={concept.name}
							/>
						))}
					</ul>
				</div>
				<p className="font-semibold">
					Deadline:{' '}
					<FormattedDate
						date={exercise.deadline}
						format={DATE_FORMAT_ENUM.DD_MM_YYYY_hh_mm_A}
					/>
				</p>
			</div>
			<div
				id="exercise-title-given"
				className="flex w-full flex-col gap-6"
			>
				<div className="flex items-center justify-between gap-4">
					<h2 className="text-3xl font-black">{exercise.title}</h2>
					<ExerciseStatusBadge
						showGrade
						exerciseStatus={exerciseSolution?.exerciseStatus}
						currentGrade={exerciseSolution?.currentGrade}
						maxGrade={exercise.maxGrade}
					/>
				</div>
				<ExerciseGiven exerciseGiven={exercise.exerciseGiven} />
			</div>
		</div>
	);
};

export default ExerciseMetadata;
