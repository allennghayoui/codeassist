'use client';

import { ColumnDef, Row } from '@tanstack/react-table';
import { CourseType } from '@/lib/types/entity-types';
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
import Link from 'next/link';
import { buildMetadataURI, checkPermission } from '@/lib/utils';
import { useSessionStore } from '@/components/providers/session-provider';

const CourseRowActionComponent = ({ row }: { row: Row<CourseType> }) => {
	const { session } = useSessionStore(state => state);

	const hasUpdateCoursePermission = checkPermission(
		'AUTHOR_COURSE',
		session?.role.permissions
	);

	const course = row.original;

	const courseURI = buildMetadataURI(course.title, course.courseId!);

	return (
		<>
			{hasUpdateCoursePermission && (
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
						<DropdownMenuItem className="hover:bg-accent hover:text-accent-foreground">
							<Link
								className="w-full"
								href={`/courses/${courseURI}`}
							>
								Edit
							</Link>
						</DropdownMenuItem>
					</DropdownMenuContent>
				</DropdownMenu>
			)}
		</>
	);
};

export const columns: ColumnDef<CourseType>[] = [
	{
		id: 'title',
		accessorKey: 'title',
		enableSorting: true,
		header: ({ column }) => {
			return (
				<Button
					variant="ghost"
					onClick={() =>
						column.toggleSorting(column.getIsSorted() === 'asc')
					}
				>
					Title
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
		id: 'instructor',
		accessorFn: course =>
			`${course.instructor.firstName} ${course.instructor.lastName}`,
		enableSorting: true,
		header: ({ column }) => (
			<Button
				variant="ghost"
				onClick={() =>
					column.toggleSorting(column.getIsSorted() === 'asc')
				}
			>
				Instructor
				{column.getIsSorted() === 'asc' && (
					<ArrowUp className="ml-2 size-4" />
				)}
				{column.getIsSorted() === 'desc' && (
					<ArrowDown className="ml-2 size-4" />
				)}
			</Button>
		)
	},
	{
		id: 'students',
		accessorFn: course => course.students.length,
		header: ({ column }) => (
			<Button
				variant="ghost"
				onClick={() =>
					column.toggleSorting(column.getIsSorted() === 'asc')
				}
			>
				Students
				{column.getIsSorted() === 'asc' && (
					<ArrowUp className="ml-2 size-4" />
				)}
				{column.getIsSorted() === 'desc' && (
					<ArrowDown className="ml-2 size-4" />
				)}
			</Button>
		)
	},
	{
		id: 'lectures',
		accessorFn: course => course.lectures.length,
		header: ({ column }) => (
			<Button
				variant="ghost"
				onClick={() =>
					column.toggleSorting(column.getIsSorted() === 'asc')
				}
			>
				Lectures
				{column.getIsSorted() === 'asc' && (
					<ArrowUp className="ml-2 size-4" />
				)}
				{column.getIsSorted() === 'desc' && (
					<ArrowDown className="ml-2 size-4" />
				)}
			</Button>
		)
	},
	{
		id: 'exercises',
		accessorFn: course => course.exercises.length,
		header: ({ column }) => {
			return (
				<Button
					variant="ghost"
					onClick={() =>
						column.toggleSorting(column.getIsSorted() === 'asc')
					}
				>
					Exercises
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
		id: 'actions',
		cell: CourseRowActionComponent
	}
];
