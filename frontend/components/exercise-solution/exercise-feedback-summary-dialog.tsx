import {
	Dialog,
	DialogContent,
	DialogDescription,
	DialogHeader,
	DialogTitle,
	DialogTrigger
} from '../ui/dialog';
import { Button } from '../ui/button';
import {
	Table,
	TableBody,
	TableCell,
	TableHead,
	TableHeader,
	TableRow
} from '@/components/ui/table';
import { ExerciseFeedbackSummaryType } from '@/lib/types/entity-types';

interface ExerciseFeedbackSummaryDialogProps {
	exerciseFeedbackSummary: ExerciseFeedbackSummaryType;
}

const ExerciseFeedbackSummaryDialog = ({
	exerciseFeedbackSummary
}: ExerciseFeedbackSummaryDialogProps) => {
	return (
		<Dialog>
			<DialogTrigger asChild>
				<Button
					variant="default"
					size="sm"
					className="h-8 border-dashed"
				>
					Feedback Summary
				</Button>
			</DialogTrigger>

			<DialogContent className="w-fit">
				<DialogHeader>
					<DialogTitle>Feedback Summary</DialogTitle>
					<DialogDescription className="w-[30rem]">
						This is a brief summary of student feedback for this
						exercise. You can view the individual feedback of a
						student in their submitted exercise solution page.
					</DialogDescription>
				</DialogHeader>

				<Table>
					<TableHeader>
						<TableRow>
							<TableHead>Concept</TableHead>
							<TableHead>Average Difficulty</TableHead>
						</TableRow>
					</TableHeader>

					<TableBody>
						{exerciseFeedbackSummary.programmingConceptDifficultyAverages.map(
							concept => (
								<TableRow key={concept.programmingConceptName}>
									<TableCell>
										{concept.programmingConceptName}
									</TableCell>

									<TableCell>
										{concept.difficultyAverage} /{' '}
										{concept.maxDifficulty}
									</TableCell>
								</TableRow>
							)
						)}
					</TableBody>
				</Table>
			</DialogContent>
		</Dialog>
	);
};

export default ExerciseFeedbackSummaryDialog;
