'use client';

import { ColumnDef, Row } from '@tanstack/react-table';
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
import { useCourseEditorStore } from '@/components/providers/course-editor-provider';
import { AccountType } from '@/lib/types/entity-types';

const StudentRowActionComponent = ({ row }: { row: Row<AccountType> }) => {
	const { removeStudent } = useCourseEditorStore(state => state);

	const student = row.original;

	return (
		<DropdownMenu>
			<DropdownMenuTrigger asChild>
				<Button variant="ghost" className="size-8 p-0">
					<span className="sr-only">Open menu</span>
					<MoreHorizontal className="size-4" />
				</Button>
			</DropdownMenuTrigger>

			<DropdownMenuContent className="bg-white text-foreground" align="end">
				<DropdownMenuLabel>Actions</DropdownMenuLabel>

				<DropdownMenuItem
					className="cursor-pointer bg-white text-foreground hover:bg-accent hover:text-accent-foreground"
					onClick={() => {
						removeStudent(student.email);
					}}
				>
					Remove
				</DropdownMenuItem>
			</DropdownMenuContent>
		</DropdownMenu>
	);
};

export const columns: ColumnDef<AccountType>[] = [
	{
		id: 'STUDENT_NAME',
		accessorFn: student => `${student.firstName} ${student.lastName}`,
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
		id: 'STUDENT_EMAIL',
		accessorKey: 'email',
		enableSorting: false,
		header: 'Email'
	},
	{
		id: 'STUDENT_EDUCATION_LEVEL',
		enableSorting: false,
		accessorFn: student => student.educationLevel!.name,
		header: 'Education Level',
		filterFn: (row, id, value) => {
			return value.includes(row.getValue(id));
		}
	},
	{
		id: 'ROLE',
		enableSorting: false,
		accessorFn: student => student.role!.name,
		header: 'Role'
	},
	{
		id: 'ACTIONS',
		cell: StudentRowActionComponent
	}
];
