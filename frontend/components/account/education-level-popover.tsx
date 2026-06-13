'use client';

import { Popover, PopoverContent, PopoverTrigger } from '../ui/popover';
import {
	Command,
	CommandEmpty,
	CommandGroup,
	CommandInput,
	CommandItem,
	CommandList
} from '../ui/command';
import { Button } from '../ui/button';
import { Check, ChevronsUpDown } from 'lucide-react';
import { cn } from '@/lib/utils';
import { useState } from 'react';
import { EducationLevelType } from '@/lib/types/entity-types';
import { SetStateAction } from 'react';

interface EducationLevelPopoverProps {
	value?: EducationLevelType;
	educationLevels: EducationLevelType[];
	onChange: (value: SetStateAction<EducationLevelType | undefined>) => void;
}

const EducationLevelPopover = ({
	value,
	educationLevels,
	onChange
}: EducationLevelPopoverProps) => {
	const [open, setOpen] = useState(false);

	return (
		<Popover open={open} onOpenChange={setOpen}>
			<PopoverTrigger asChild>
				<Button
					variant="outline"
					role="combobox"
					aria-expanded={open}
					className="w-full justify-between"
				>
					{value
						? educationLevels.find(
								educationLevel =>
									educationLevel.name === value.name
							)?.name
						: 'Select Education Level'}
					<ChevronsUpDown className="ml-2 size-4 shrink-0 opacity-50" />
				</Button>
			</PopoverTrigger>
			<PopoverContent className="w-[23rem] p-0">
				<Command>
					<CommandInput placeholder="Search Education Levels" />
					<CommandList>
						<CommandEmpty>No education level found.</CommandEmpty>
						<CommandGroup>
							{educationLevels.map(educationLevel => (
								<CommandItem
									key={educationLevel.name}
									value={educationLevel.name}
									onSelect={currentValue => {
										onChange(
											currentValue === value?.name
												? undefined
												: educationLevel
										);
										setOpen(false);
									}}
								>
									<Check
										className={cn(
											'mr-2 size-4',
											value?.name === educationLevel.name
												? 'opacity-100'
												: 'opacity-0'
										)}
									/>
									{educationLevel.name}
								</CommandItem>
							))}
						</CommandGroup>
					</CommandList>
				</Command>
			</PopoverContent>
		</Popover>
	);
};

export default EducationLevelPopover;
