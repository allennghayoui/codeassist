'use client';

import {
	ColumnDef,
	flexRender,
	SortingState,
	getCoreRowModel,
	useReactTable,
	PaginationState,
	ColumnFiltersState
} from '@tanstack/react-table';

import {
	Table,
	TableBody,
	TableCell,
	TableHead,
	TableHeader,
	TableRow
} from '@/components/ui/table';
import { useState } from 'react';
import { useRouter, useSearchParams } from 'next/navigation';
import { CourseType } from '@/lib/types/entity-types';
import {
	buildCourseFilters,
	buildFilters,
	buildMetadataURI,
	buildSearchParams
} from '@/lib/utils';
import DataTablePagination from '@/components/data-table-pagination';
import CourseTableFilterInput from './course-table-filter-input';
import Link from 'next/link';
import { Button } from '@/components/ui/button';

interface CourseDataTableProps<TData, TValue> {
	columns: ColumnDef<TData, TValue>[];
	data: TData[];
	pageNumbers: (number | null)[];
	hasManageCoursesPermission: boolean;
}

export const CourseDataTable = <TData extends CourseType, TValue>({
	columns,
	data,
	pageNumbers,
	hasManageCoursesPermission
}: CourseDataTableProps<TData, TValue>) => {
	const router = useRouter();
	const searchParams = useSearchParams();

	const initialSortId = searchParams.get('sortId') ?? 'TITLE';
	const initialSortDir = searchParams.get('sortDir') ?? 'DESC';
	const initialPageIndex = parseInt(searchParams.get('page') ?? '1');

	const [sorting, setSorting] = useState<SortingState>([
		{ id: initialSortId, desc: initialSortDir === 'DESC' }
	]);

	const [pagination, setPagination] = useState<PaginationState>({
		pageIndex: initialPageIndex,
		pageSize: 10
	});

	const [columnFilters, setColumnFilters] = useState<ColumnFiltersState>([
		{ id: 'title', value: '' },
		{ id: 'instructor', value: '' }
	]);

	const table = useReactTable({
		data,
		columns,
		getCoreRowModel: getCoreRowModel(),

		// Pagination Configuration
		manualPagination: true,
		rowCount: 10,
		onPaginationChange: updater => {
			const newPaginationValue =
				updater instanceof Function ? updater(pagination) : updater;

			const parameters = {
				sortId: sorting[0].id,
				sortDir: sorting[0].desc ? 'DESC' : 'ASC',
				page: newPaginationValue.pageIndex,
				filters: buildFilters(
					buildCourseFilters,
					columnFilters,
					searchParams
				)
			};

			const queryParameters = buildSearchParams(parameters);

			router.replace(queryParameters);
			setPagination(updater);
		},

		// Sorting Configuration
		enableSortingRemoval: false,
		manualSorting: true,
		onSortingChange: updater => {
			const newSortingValue =
				updater instanceof Function ? updater(sorting) : updater;

			const parameters = {
				sortId: newSortingValue[0].id,
				sortDir: newSortingValue[0].desc ? 'DESC' : 'ASC',
				page: pagination.pageIndex,
				filters: buildFilters(
					buildCourseFilters,
					columnFilters,
					searchParams
				)
			};

			const queryParameters = buildSearchParams(parameters);

			router.replace(queryParameters);

			setSorting(updater);
		},

		// Filtering Configuration
		manualFiltering: true,
		onColumnFiltersChange: updater => {
			const newFilteredValue =
				updater instanceof Function ? updater(columnFilters) : updater;

			const filters = buildFilters(
				buildCourseFilters,
				newFilteredValue,
				searchParams
			);

			const parameters = {
				filters: filters,
				page: pagination.pageIndex,
				sortId: sorting[0].id,
				sortDir: sorting[0].desc ? 'DESC' : 'ASC'
			};

			const queryParameters = buildSearchParams(parameters);

			router.replace(queryParameters);

			setColumnFilters(updater);
		},

		// States
		state: {
			sorting,
			pagination,
			columnFilters
		}
	});

	return (
		<div className="flex flex-col items-start gap-4">
			<div className="flex w-full flex-col items-start justify-between gap-2 lg:flex-row lg:items-end">
				<CourseTableFilterInput table={table} />

				{hasManageCoursesPermission && (
					<Button asChild variant={'default'}>
						<Link href={'/courses/new'}>Add Course</Link>
					</Button>
				)}
			</div>
			<div className="flex w-full flex-col items-center gap-10">
				<div className="w-full rounded-md border last:rounded-b-none">
					<Table className="rounded-md bg-white text-center text-foreground last:rounded-b-none">
						<TableHeader>
							{table.getHeaderGroups().map(headerGroup => (
								<TableRow key={headerGroup.id}>
									{headerGroup.headers.map(header => (
										<TableHead
											className="text-center"
											key={header.id}
										>
											{header.isPlaceholder
												? null
												: flexRender(
														header.column.columnDef
															.header,
														header.getContext()
													)}
										</TableHead>
									))}
								</TableRow>
							))}
						</TableHeader>
						<TableBody>
							{table.getRowModel().rows?.length ? (
								table.getRowModel().rows.map(row => (
									<TableRow
										className="relative h-12 cursor-pointer"
										key={row.id}
										data-state={
											row.getIsSelected() && 'selected'
										}
										onClick={() =>
											router.push(
												`/courses/${buildMetadataURI(row.original.title, row.original.courseId!)}`
											)
										}
									>
										{row.getVisibleCells().map(cell => (
											<TableCell key={cell.id}>
												{flexRender(
													cell.column.columnDef.cell,
													cell.getContext()
												)}
											</TableCell>
										))}
									</TableRow>
								))
							) : (
								<TableRow>
									<TableCell
										colSpan={columns.length}
										className="h-24 text-center"
									>
										No results.
									</TableCell>
								</TableRow>
							)}
						</TableBody>
					</Table>
				</div>
				<DataTablePagination table={table} pageNumbers={pageNumbers} />
			</div>
		</div>
	);
};

export default CourseDataTable;
