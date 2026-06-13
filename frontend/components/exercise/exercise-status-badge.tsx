'use client';

import { Badge } from '../ui/badge';

interface ExerciseStatusBadgeProps {
	exerciseStatus?: string;
	currentGrade?: number;
	maxGrade?: number;
	showGrade?: boolean;
}

const ExerciseStatusBadge = ({
	exerciseStatus,
	currentGrade,
	maxGrade,
	showGrade = false
}: ExerciseStatusBadgeProps) => {
	return (
		<>
			{exerciseStatus === 'SUBMITTED' && (
				<Badge className="mt-1 rounded-3xl bg-blue-600 px-2 py-1 text-xs text-white">
					{exerciseStatus}
				</Badge>
			)}

			{exerciseStatus === 'GRADED' &&
				(showGrade ? (
					<p className="mt-1 rounded-3xl bg-green-600 px-2 py-1 text-xs text-white">
						{currentGrade + '/' + maxGrade}
					</p>
				) : (
					<p className="mt-1 rounded-3xl bg-green-600 px-2 py-1 text-xs text-white">
						{exerciseStatus}
					</p>
				))}
		</>
	);
};

export default ExerciseStatusBadge;
