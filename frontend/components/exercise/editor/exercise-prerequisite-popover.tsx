import { useExerciseEditorStore } from '@/components/providers/exercise-editor-provider';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import {
	Command,
	CommandEmpty,
	CommandGroup,
	CommandItem,
	CommandList
} from '@/components/ui/command';
import {
	Popover,
	PopoverContent,
	PopoverTrigger
} from '@/components/ui/popover';
import { Separator } from '@/components/ui/separator';
import { ExerciseType } from '@/lib/types/entity-types';
import { cn, extractMetadataFromURI } from '@/lib/utils';
import { CheckIcon, PlusCircledIcon } from '@radix-ui/react-icons';
import { useParams } from 'next/navigation';

interface ExercisePrerequisitePopoverProps {
	courseExercises?: ExerciseType[];
}

const ExercisePrerequisitePopover = ({
	courseExercises
}: ExercisePrerequisitePopoverProps) => {
	const params: { courseURI: string; exerciseURI: string } = useParams();

	const { id: currentExerciseId } = extractMetadataFromURI(
		params.exerciseURI
	);

	const {
		exercisePrerequisites,
		addExercisePrerequisite,
		removeExercisePrerequisite
	} = useExerciseEditorStore(state => state);

	const selectedValues = new Set();

	if (exercisePrerequisites) {
		for (const exercisePrerequisite of exercisePrerequisites) {
			if (
				courseExercises?.find(
					exercise => exercise.title === exercisePrerequisite.title
				)
			) {
				selectedValues.add(exercisePrerequisite.title);
			}
		}
	}

	return (
		<Popover>
			<PopoverTrigger asChild>
				<Button
					variant="outline"
					size="sm"
					className="h-10 w-full border-dashed"
				>
					<PlusCircledIcon className="mr-2 size-4" />
					Exercises
					{selectedValues?.size > 0 && (
						<>
							<Separator
								orientation="vertical"
								className="mx-2 h-4"
							/>
							<Badge
								variant="secondary"
								className="rounded-sm px-1 font-normal"
							>
								{selectedValues.size} selected
							</Badge>
						</>
					)}
				</Button>
			</PopoverTrigger>
			<PopoverContent className="w-[30rem] p-0" align="center">
				<Command>
					<CommandList>
						<CommandEmpty>No results found.</CommandEmpty>
						<CommandGroup>
							{courseExercises
								?.filter(
									exercise =>
										exercise.exerciseId !==
										currentExerciseId
								)
								?.map(exercise => {
									const isSelected = selectedValues.has(
										exercise.title
									);
									return (
										<CommandItem
											key={exercise.title}
											onSelect={() => {
												if (isSelected) {
													removeExercisePrerequisite(
														exercise.exerciseId!
													);
												} else {
													addExercisePrerequisite(
														exercise
													);
												}
											}}
										>
											<div
												className={cn(
													'border-primary mr-2 flex size-4 items-center justify-center rounded-sm border',
													isSelected
														? 'bg-primary text-primary-foreground'
														: 'opacity-50 [&_svg]:invisible'
												)}
											>
												<CheckIcon
													className={cn('size-4')}
												/>
											</div>
											<span>{exercise.title}</span>
										</CommandItem>
									);
								})}
						</CommandGroup>
					</CommandList>
				</Command>
			</PopoverContent>
		</Popover>
	);
};

export default ExercisePrerequisitePopover;
