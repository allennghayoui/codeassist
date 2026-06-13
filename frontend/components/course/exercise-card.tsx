import type {
	CourseType,
	ExerciseSolutionType,
	ExerciseType
} from '@/lib/types/entity-types';
import type { SessionType } from '@/lib/types/auth-types';

import {
	buildMetadataURI,
	checkPermission,
	DATE_FORMAT_ENUM,
	formatDateFromStringToLocalTimezone
} from '@/lib/utils';
import ExerciseStatusBadge from '../exercise/exercise-status-badge';
import DifficultyLevelBadge from '../exercise/difficulty-level-badge';
import Link from 'next/link';
import FormattedDate from '../formatted-date';

interface ExerciseCardProps {
	exercise: ExerciseType;
	exerciseSolution?: ExerciseSolutionType | null;
	session: SessionType;
	course: CourseType;
}

const ExerciseCard = ({
	exercise,
	exerciseSolution,
	session,
	course
}: ExerciseCardProps) => {
	const hasUpdateExercisePermissions = checkPermission(
		'AUTHOR_COURSE',
		session.role.permissions
	);

	const courseURI = buildMetadataURI(course.title, course.courseId!);
	const exerciseURI = buildMetadataURI(exercise.title!, exercise.exerciseId!);

	return (
		<div className="flex w-full flex-col">
			<div className="flex flex-col gap-4 pb-8">
				<h4 className="text-lg font-semibold">{exercise.title}</h4>
				<div className="flex items-center justify-between text-sm font-medium">
					<div className="flex flex-col items-start gap-4">
						<p className="text-xs">
							Created:{' '}
							{formatDateFromStringToLocalTimezone(
								exercise.createdAt,
								DATE_FORMAT_ENUM.DD_MM_YYYY
							)}
						</p>
						<p className="text-xs">
							Deadline:{' '}
							<FormattedDate
								date={exercise.deadline}
								format={DATE_FORMAT_ENUM.DD_MM_YYYY_hh_mm_A}
							/>
						</p>
					</div>

					{/* Instructor Controls */}
					{hasUpdateExercisePermissions && (
						<div className="flex flex-col items-start gap-4">
							<Link
								className="underline underline-offset-2 hover:scale-110"
								href={`/courses/${courseURI}/exercises/${exerciseURI}`}
							>
								Edit
							</Link>
							<Link
								className="underline underline-offset-2 hover:scale-110"
								href={`/courses/${courseURI}/exercises/${exerciseURI}/solutions?page=1`}
							>
								Solutions
							</Link>
						</div>
					)}
				</div>
			</div>
			<div className="flex items-end justify-between text-white">
				<DifficultyLevelBadge
					difficultyLevel={exercise.difficultyLevel}
				/>
				{!hasUpdateExercisePermissions && (
					<ExerciseStatusBadge
						showGrade
						exerciseStatus={exerciseSolution?.exerciseStatus}
						currentGrade={exerciseSolution?.currentGrade}
						maxGrade={exercise.maxGrade}
					/>
				)}
			</div>
		</div>
	);
};

export default ExerciseCard;
