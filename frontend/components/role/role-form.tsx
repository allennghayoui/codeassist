'use client';

import ActionButton from '../action-button';
import { Input } from '../ui/input';
import { ResourceType, RoleType } from '@/lib/types/entity-types';
import { useRolePermissionsStore } from '../providers/role-permissions-provider';
import { Popover, PopoverContent, PopoverTrigger } from '../ui/popover';
import { Button } from '../ui/button';
import { CheckIcon, PlusCircledIcon } from '@radix-ui/react-icons';
import { Separator } from '../ui/separator';
import { Badge } from '../ui/badge';
import {
	Command,
	CommandEmpty,
	CommandGroup,
	CommandItem,
	CommandList
} from '../ui/command';
import { cn } from '@/lib/utils';

interface RoleFormProps {
	role?: RoleType;
	resources: ResourceType[];
	onSave: (formData: FormData, roleId?: number) => void;
}

const RoleForm = ({ role, resources, onSave }: RoleFormProps) => {
	const { rolePermissions, addPermission, removePermission } =
		useRolePermissionsStore(state => state);

	return (
		<form
			className="flex flex-col items-center gap-10"
			action={formData => onSave(formData, role?.roleId)}
			id="saveRoleForm"
		>
			<div className="flex w-full flex-col items-start">
				<label>Role Name</label>
				<Input
					required
					type="text"
					placeholder="Name"
					defaultValue={role?.name}
					name="roleName"
				/>
			</div>

			<div className="grid grid-cols-2 gap-x-20 gap-y-10">
				{resources.map(resource => {
					const selectedValues = new Set();

					for (const resourcePermission of resource.permissions) {
						if (
							rolePermissions.find(
								permission =>
									permission.name === resourcePermission.name
							)
						) {
							selectedValues.add(resourcePermission.name);
						}
					}

					return (
						<Popover key={resource.resourceId}>
							<PopoverTrigger asChild>
								<Button
									variant="outline"
									size="sm"
									className="h-8 border-dashed"
								>
									<PlusCircledIcon className="mr-2 size-4" />
									{resource.name}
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
							<PopoverContent className="w-fit p-0" align="start">
								<Command>
									<CommandList>
										<CommandEmpty>
											No results found.
										</CommandEmpty>
										<CommandGroup>
											{resource.permissions.map(
												resourcePermission => {
													const isSelected =
														rolePermissions.find(
															permission =>
																permission.name ===
																resourcePermission.name
														);
													return (
														<CommandItem
															key={
																resourcePermission.name
															}
															onSelect={() => {
																if (
																	isSelected
																) {
																	removePermission(
																		resourcePermission.name
																	);
																} else {
																	addPermission(
																		resourcePermission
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
																	className={cn(
																		'size-4'
																	)}
																/>
															</div>
															<span>
																{
																	resourcePermission.name
																}
															</span>
														</CommandItem>
													);
												}
											)}
										</CommandGroup>
									</CommandList>
								</Command>
							</PopoverContent>
						</Popover>
					);
				})}
			</div>

			<ActionButton
				text={role?.roleId ? 'Save' : 'Add'}
				disabledText={role?.roleId ? 'Saving...' : 'Adding...'}
				formId={'saveRoleForm'}
			/>
		</form>
	);
};

export default RoleForm;
