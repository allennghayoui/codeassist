'use client';

import { ColumnDef } from '@tanstack/react-table';
import { Button } from '@/components/ui/button';
import { ArrowDown, ArrowUp } from 'lucide-react';
import { MoreHorizontal } from 'lucide-react';
import {
	DropdownMenu,
	DropdownMenuContent,
	DropdownMenuItem,
	DropdownMenuLabel,
	DropdownMenuTrigger
} from '@/components/ui/dropdown-menu';
import { AccountType } from '@/lib/types/entity-types';
import { formatFullName } from '@/lib/utils';
import Link from 'next/link';
import ActionButton from '@/components/action-button';
import { deleteAccount } from '@/app/(actions)/account-actions';
import { toast } from 'sonner';

export const columns: ColumnDef<AccountType>[] = [
	{
		id: 'name',
		accessorFn: account =>
			formatFullName(account.firstName, account.lastName),
		enableSorting: true,
		header: ({ column }) => {
			return (
				<Button
					variant="ghost"
					onClick={() =>
						column.toggleSorting(column.getIsSorted() === 'asc')
					}
				>
					Name
					{column.getIsSorted() === 'asc' && (
						<ArrowUp className="ml-2 size-4" />
					)}
					{column.getIsSorted() === 'desc' && (
						<ArrowDown className="ml-2 size-4" />
					)}
				</Button>
			);
		}
	},
	{
		id: 'email',
		accessorKey: 'email',
		enableSorting: false,
		header: 'Email'
	},
	{
		id: 'role',
		enableSorting: false,
		accessorFn: student => student.role!.name,
		header: 'Role'
	},
	{
		id: 'actions',
		cell: ({ row }) => {
			const account = row.original;

			return (
				<>
					<DropdownMenu>
						<DropdownMenuTrigger asChild>
							<Button variant="ghost" className="size-8 p-0">
								<span className="sr-only">Open menu</span>
								<MoreHorizontal className="size-4" />
							</Button>
						</DropdownMenuTrigger>

						<DropdownMenuContent
							className="bg-white text-foreground"
							align="end"
						>
							<DropdownMenuLabel>Actions</DropdownMenuLabel>
							<DropdownMenuItem asChild>
								<Link
									className="cursor-pointer hover:bg-accent hover:text-accent-foreground"
									href={`/accounts/${account.accountId}`}
								>
									Edit
								</Link>
							</DropdownMenuItem>

							<form
								action={async () => {
									const result = await deleteAccount(
										account.accountId!
									);

									if (result?.error) {
										toast.error(result?.error);
									}
									toast.success(result.message);
								}}
								id="deleteAccountForm"
							></form>

							<DropdownMenuItem asChild>
								<ActionButton
									askForConfirmation
									className="flex h-8 w-full cursor-pointer flex-col items-start bg-transparent text-sm font-normal text-foreground duration-0 hover:bg-accent hover:text-accent-foreground hover:drop-shadow-none"
									text={'Delete'}
									formId={'deleteAccountForm'}
									disabledText={'Deleting...'}
								/>
							</DropdownMenuItem>
						</DropdownMenuContent>
					</DropdownMenu>
				</>
			);
		}
	}
];
