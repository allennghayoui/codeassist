import {
	ProgrammingConceptFeedbackType,
	ProgrammingConceptType
} from '@/lib/types/entity-types';
import {
	Table,
	TableBody,
	TableCell,
	TableHead,
	TableHeader,
	TableRow
} from '../ui/table';
import { SetStateAction } from 'react';

interface ProgrammingConceptsFeedbackTableProps {
	programmingConcepts: ProgrammingConceptType[];
	setConceptFeedbacks: (
		conceptFeedbacks: SetStateAction<ProgrammingConceptFeedbackType[]>
	) => void;
}

const ProgrammingConceptsFeedbackTable = ({
	programmingConcepts,
	setConceptFeedbacks
}: ProgrammingConceptsFeedbackTableProps) => {
	const handleDifficultyChange = (
		targetConcept: ProgrammingConceptType,
		newValue: string
	) => {
		const newFeedback = {
			programmingConceptId: targetConcept.programmingConceptId,
			difficulty: parseInt(newValue)
		};

		setConceptFeedbacks(prevFeedbacks => [
			...prevFeedbacks.filter(
				feedback =>
					feedback.programmingConceptId !==
					targetConcept.programmingConceptId
			),
			newFeedback
		]);
	};

	return (
		<Table>
			<TableHeader>
				<TableRow>
					<TableHead>Concept</TableHead>
					<TableHead>1</TableHead>
					<TableHead>2</TableHead>
					<TableHead>3</TableHead>
					<TableHead>4</TableHead>
					<TableHead>5</TableHead>
				</TableRow>
			</TableHeader>
			<TableBody>
				{programmingConcepts.map(concept => (
					<TableRow key={concept.name}>
						<TableCell>{concept.name}</TableCell>
						<TableCell>
							<input
								type="radio"
								name={concept.name}
								required
								value="1"
								id="1-id"
								onChange={event =>
									handleDifficultyChange(
										concept,
										event.target.value
									)
								}
							/>
						</TableCell>

						<TableCell>
							<input
								type="radio"
								name={concept.name}
								required
								value="2"
								id="2-id"
								onChange={event =>
									handleDifficultyChange(
										concept,
										event.target.value
									)
								}
							/>
						</TableCell>

						<TableCell>
							<input
								type="radio"
								name={concept.name}
								required
								value="3"
								id="3-id"
								onChange={event =>
									handleDifficultyChange(
										concept,
										event.target.value
									)
								}
							/>
						</TableCell>

						<TableCell>
							<input
								type="radio"
								name={concept.name}
								required
								value="4"
								id="4-id"
								onChange={event =>
									handleDifficultyChange(
										concept,
										event.target.value
									)
								}
							/>
						</TableCell>

						<TableCell>
							<input
								type="radio"
								name={concept.name}
								required
								value="5"
								id="5-id"
								onChange={event =>
									handleDifficultyChange(
										concept,
										event.target.value
									)
								}
							/>
						</TableCell>
					</TableRow>
				))}
			</TableBody>
		</Table>
	);
};

export default ProgrammingConceptsFeedbackTable;
