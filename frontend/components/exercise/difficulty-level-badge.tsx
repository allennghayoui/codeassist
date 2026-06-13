import { Badge } from '../ui/badge';

import { cn } from '@/lib/utils';

import { DifficultyLevelType } from '@/lib/types/entity-types';

interface DifficultyLevelBadgeProps {
	difficultyLevel: DifficultyLevelType;
}

const DifficultyLevelBadge = ({
	difficultyLevel
}: DifficultyLevelBadgeProps) => {
	return (
		<Badge
			className={cn(
				'text-white',
				{
					'bg-green-500 text-xs font-bold':
						difficultyLevel.name === 'EASY'
				},
				{
					'bg-yellow-500 text-xs font-bold':
						difficultyLevel.name === 'INTERMEDIATE'
				},
				{
					'bg-red-600 text-xs font-bold':
						difficultyLevel.name === 'HARD'
				}
			)}
		>
			{difficultyLevel.name}
		</Badge>
	);
};

export default DifficultyLevelBadge;
