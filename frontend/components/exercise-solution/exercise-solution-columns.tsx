'use client';

import { ColumnDef } from '@tanstack/react-table';
import { ExerciseSolutionType, ExerciseType } from '@/lib/types/entity-types';
import ExerciseStatusBadge from '../exercise/exercise-status-badge';
import { Button } from '../ui/button';
import { ArrowDown, ArrowUp, MoreHorizontal } from 'lucide-react';
import {
	DropdownMenu,
	DropdownMenuContent,
	DropdownMenuItem,
	DropdownMenuLabel,
	DropdownMenuTrigger
} from '../ui/dropdown-menu';
import Link from 'next/link';
import { DATE_FORMAT_ENUM } from '@/lib/utils';
import FormattedDate from '../formatted-date';

export const columns: ColumnDef<
	ExerciseSolutionType & {
		exercise: ExerciseType;
	}
>[] = [
	{
		id: 'name',
		accessorKey: 'studentName',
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
		id: 'exerciseStatusName',
		accessorFn: row => row.exerciseStatus,
		header: 'Status',
		filterFn: (row, columnId, filterValues: string[]) => {
			if (!filterValues.length) return true;
			return filterValues.includes(row.getValue(columnId));
		},
		cell: ({ row }) => {
			const { exercise, ...exerciseSolution } = row.original;
			return (
				<div className="mx-auto w-fit">
					<ExerciseStatusBadge
						exerciseStatus={exerciseSolution?.exerciseStatus}
						currentGrade={exerciseSolution?.currentGrade}
						maxGrade={exercise.maxGrade}
					/>
				</div>
			);
		},
		enableSorting: false,
		enableColumnFilter: true
	},
	{
		id: 'currentGrade',
		enableSorting: true,
		header: ({ column }) => (
			<Button
				variant="ghost"
				onClick={() =>
					column.toggleSorting(column.getIsSorted() === 'asc')
				}
			>
				Grade
				{column.getIsSorted() === 'asc' && (
					<ArrowUp className="ml-2 size-4" />
				)}
				{column.getIsSorted() === 'desc' && (
					<ArrowDown className="ml-2 size-4" />
				)}
			</Button>
		),
		cell: ({ row }) => {
			const { exercise, currentGrade } = row.original;
			if (!currentGrade) {
				return `---/${exercise.maxGrade}`;
			}
			return `${currentGrade}/${exercise.maxGrade}`;
		}
	},
	{
		id: 'submittedOn',
		accessorKey: 'submittedOn',
		enableSorting: true,
		header: ({ column }) => {
			return (
				<Button
					variant={'ghost'}
					onClick={() =>
						column.toggleSorting(column.getIsSorted() === 'asc')
					}
				>
					Submitted On
					{column.getIsSorted() === 'asc' && (
						<ArrowUp className="ml-2 size-4" />
					)}
					{column.getIsSorted() === 'desc' && (
						<ArrowDown className="ml-2 size-4" />
					)}
				</Button>
			);
		},
		cell: ({ row }) => {
			return (
				<FormattedDate
					date={row.original.submittedOn}
					format={DATE_FORMAT_ENUM.DD_MM_YYYY_hh_mm_A}
				/>
			);
		}
	},
	{
		id: 'actions',
		cell: ({ row }) => {
			const exerciseSolution = row.original;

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
									href={`solutions/${exerciseSolution.exerciseSolutionId}`}
								>
									Edit
								</Link>
							</DropdownMenuItem>
						</DropdownMenuContent>
					</DropdownMenu>
				</>
			);
		}
	}
];
