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
import { LectureType } from '@/lib/types/entity-types';
import { cn } from '@/lib/utils';
import { CheckIcon, PlusCircledIcon } from '@radix-ui/react-icons';

interface LecturePrerequisitePopoverProps {
	courseLectures?: LectureType[];
}

const LecturePrerequisitePopover = ({
	courseLectures
}: LecturePrerequisitePopoverProps) => {
	const {
		lecturePrerequisites,
		addLecturePrerequisite,
		removeLecturePrerequisite
	} = useExerciseEditorStore(state => state);

	const selectedValues = new Set();

	if (lecturePrerequisites) {
		for (const lecturePrerequisite of lecturePrerequisites) {
			if (
				courseLectures?.find(
					lecture => lecture.name === lecturePrerequisite.name
				)
			) {
				selectedValues.add(lecturePrerequisite.name);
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
					Lectures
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
							{courseLectures?.map(lecture => {
								const isSelected = selectedValues.has(
									lecture.name
								);
								return (
									<CommandItem
										key={lecture.name}
										onSelect={() => {
											if (isSelected) {
												removeLecturePrerequisite(
													lecture.lectureId!
												);
											} else {
												addLecturePrerequisite(lecture);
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
										<span>{lecture.name}</span>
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

export default LecturePrerequisitePopover;
