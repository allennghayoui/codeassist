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
import { SetStateAction, useState } from 'react';
import { RoleType } from '@/lib/types/entity-types';

interface RoleSelectionPopoverProps {
	value?: RoleType;
	roles: RoleType[];
	onChange: (value: SetStateAction<RoleType | undefined>) => void;
}

const RoleSelectionPopover = ({
	value,
	roles,
	onChange
}: RoleSelectionPopoverProps) => {
	const [open, setOpen] = useState(false);

	return (
		<Popover open={open} onOpenChange={setOpen}>
			<PopoverTrigger className="w-full" asChild>
				<Button
					variant="outline"
					role="combobox"
					aria-expanded={open}
					className="justify-between"
				>
					{value
						? roles.find(role => role.name === value.name)?.name
						: 'Select Role'}
					<ChevronsUpDown className="ml-2 size-4 shrink-0 opacity-50" />
				</Button>
			</PopoverTrigger>
			<PopoverContent className="w-[23rem] p-0">
				<Command>
					<CommandInput placeholder="Search Roles" />
					<CommandList>
						<CommandEmpty>No role found.</CommandEmpty>
						<CommandGroup>
							{roles.map(role => (
								<CommandItem
									key={role.name}
									value={role.name}
									onSelect={currentValue => {
										onChange(
											currentValue === value?.name
												? undefined
												: role
										);
										setOpen(false);
									}}
								>
									<Check
										className={cn(
											'mr-2 size-4',
											value?.name === role.name
												? 'opacity-100'
												: 'opacity-0'
										)}
									/>
									{role.name}
								</CommandItem>
							))}
						</CommandGroup>
					</CommandList>
				</Command>
			</PopoverContent>
		</Popover>
	);
};

export default RoleSelectionPopover;
