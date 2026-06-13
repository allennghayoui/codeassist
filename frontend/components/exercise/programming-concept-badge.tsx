import { Badge } from '../ui/badge';

interface ProgrammingConceptBadgeProps {
	conceptName: string;
}

const ProgrammingConceptBadge = ({
	conceptName
}: ProgrammingConceptBadgeProps) => {
	return (
		<Badge variant="default" className="text-xs">
			{conceptName}
		</Badge>
	);
};

export default ProgrammingConceptBadge;
