'use client';

import { Badge } from '../ui/badge';

interface AIConfigStatusBadgeProps {
	isConfigured: boolean;
}

const AIConfigStatusBadge = ({ isConfigured }: AIConfigStatusBadgeProps) => {
	return (
		<>
			{isConfigured && (
				<Badge className="h-5 bg-green-600 text-xs">Configured</Badge>
			)}

			{!isConfigured && (
				<Badge className="h-5 bg-red-600 text-xs">Not configured</Badge>
			)}
		</>
	);
};

export default AIConfigStatusBadge;
