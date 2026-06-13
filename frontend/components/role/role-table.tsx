'use client';

import { ResourceType, RoleType } from '@/lib/types/entity-types';
import {
	Table,
	TableBody,
	TableCell,
	TableHead,
	TableHeader,
	TableRow
} from '../ui/table';
import { useState } from 'react';
import {
	DropdownMenu,
	DropdownMenuContent,
	DropdownMenuItem,
	DropdownMenuLabel,
	DropdownMenuTrigger
} from '../ui/dropdown-menu';
import { Button } from '../ui/button';
import { MoreHorizontal } from 'lucide-react';
import RoleForm from './role-form';
import { toast } from 'sonner';
import {
	Dialog,
	DialogContent,
	DialogHeader,
	DialogTrigger,
	DialogTitle
} from '../ui/dialog';
import { deleteRole, saveRole } from '@/app/(actions)/role-actions';
import { useRolePermissionsStore } from '../providers/role-permissions-provider';

interface RoleTableProps {
	roles: RoleType[];
	resources: ResourceType[];
}

export const RoleTable = ({ roles, resources }: RoleTableProps) => {
	const [editRole, setEditRole] = useState<RoleType | undefined>(undefined);

	const { rolePermissions, setPermissions } = useRolePermissionsStore(
		state => state
	);

	const [isExistingRoleDialogOpen, setIsExistingRoleDialogOpen] =
		useState(false);

	const [isNewRoleDialogOpen, setIsNewRoleDialogOpen] = useState(false);

	const handleSaveRole = async (formData: FormData, roleId?: number) => {
		if (rolePermissions?.length === 0) {
			toast.error('Roles must have at least one permission.');
			return;
		}

		formData.append(
			'permissions',
			JSON.stringify(
				rolePermissions.map(rolePermission => ({
					name: rolePermission.name
				}))
			)
		);

		const result = await saveRole(formData, roleId);

		if (result?.error) {
			toast.error(result.error);
			return;
		}

		if (isExistingRoleDialogOpen) setIsExistingRoleDialogOpen(false);
		if (isNewRoleDialogOpen) setIsNewRoleDialogOpen(false);

		toast.success(result?.message);
	};

	const handleDeleteRole = async (roleId: number) => {
		const result = await deleteRole(roleId!);

		if (result?.error) {
			toast.error(result.error);
			return;
		}

		toast.success(result.message);
	};

	return (
		<div>
			<div className="flex flex-col items-center gap-10">
				<Dialog
					open={isExistingRoleDialogOpen}
					onOpenChange={open => {
						setIsExistingRoleDialogOpen(open);
						if (!open) setEditRole(undefined);
					}}
				>
					<Table className="rounded-md bg-white text-foreground last:rounded-b-none">
						<TableHeader>
							<TableRow>
								<TableHead>Name</TableHead>
							</TableRow>
						</TableHeader>

						<TableBody>
							{roles.map(role => (
								<TableRow key={role.roleId}>
									<TableCell className="flex items-center justify-between">
										{role.name}

										<DropdownMenu>
											<DropdownMenuTrigger asChild>
												<Button
													variant="ghost"
													className="size-8 p-0"
												>
													<span className="sr-only">
														Open menu
													</span>
													<MoreHorizontal className="size-4" />
												</Button>
											</DropdownMenuTrigger>

											<DropdownMenuContent
												className="bg-white text-foreground"
												align="end"
											>
												<DropdownMenuLabel>
													Actions
												</DropdownMenuLabel>

												<DialogTrigger asChild>
													<DropdownMenuItem
														onClick={() => {
															setPermissions(
																role?.permissions
															);
															setEditRole(role);
														}}
														className="hover:bg-accent hover:text-accent-foreground"
													>
														Edit
													</DropdownMenuItem>
												</DialogTrigger>

												<DropdownMenuItem
													onClick={() =>
														handleDeleteRole(
															role.roleId!
														)
													}
													className="hover:bg-accent hover:text-accent-foreground"
												>
													Delete
												</DropdownMenuItem>
											</DropdownMenuContent>
										</DropdownMenu>
									</TableCell>
								</TableRow>
							))}
						</TableBody>
					</Table>
					<DialogContent className="w-[40rem]">
						<DialogHeader>
							<DialogTitle>Edit Role</DialogTitle>
						</DialogHeader>
						<RoleForm
							role={editRole}
							resources={resources}
							onSave={handleSaveRole}
						/>
					</DialogContent>
				</Dialog>

				<Dialog
					open={isNewRoleDialogOpen}
					onOpenChange={open => {
						setIsNewRoleDialogOpen(open);
						setEditRole(undefined);
						setPermissions([]);
					}}
				>
					<DialogTrigger asChild>
						<Button className="text-lg">+ New Role</Button>
					</DialogTrigger>

					<DialogContent className="w-fit">
						<DialogHeader>
							<DialogTitle>New Role</DialogTitle>
						</DialogHeader>
						<RoleForm
							resources={resources}
							onSave={handleSaveRole}
						/>
					</DialogContent>
				</Dialog>
			</div>
		</div>
	);
};

export default RoleTable;
