'use client';

import {
	ColumnDef,
	flexRender,
	SortingState,
	getCoreRowModel,
	useReactTable,
	PaginationState,
	ColumnFiltersState,
	getFilteredRowModel,
	getSortedRowModel,
	getPaginationRowModel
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
import { AccountType, EducationLevelType } from '@/lib/types/entity-types';
import DataTablePagination from '@/components/data-table-pagination';
import StudentsTableFilterInput from './students-table-filter-input';
import { useSearchParams } from 'next/navigation';
import EducationLevelFilterPopover from './education-level-filter-popover';
import AddStudentsDialog from '../add-students-dialog';

interface StudentsDataTableProps<TData, TValue> {
	columns: ColumnDef<TData, TValue>[];
	data: TData[];
	educationLevels: EducationLevelType[];
}

export const StudentsDataTable = <TData extends AccountType, TValue>({
	columns,
	data,
	educationLevels
}: StudentsDataTableProps<TData, TValue>) => {
	const searchParams = useSearchParams();

	const initialSortId = searchParams.get('sortId') ?? 'STUDENT_NAME';
	const initialSortDir = searchParams.get('sortDir') ?? 'DESC';
	const initialPageIndex = parseInt(searchParams.get('page') ?? '1');

	const [sorting, setSorting] = useState<SortingState>([
		{ id: initialSortId, desc: initialSortDir === 'DESC' }
	]);

	const [pagination, setPagination] = useState<PaginationState>({
		pageIndex: initialPageIndex,
		pageSize: 10
	});

	const [columnFilters, setColumnFilters] = useState<ColumnFiltersState>([]);

	const table = useReactTable({
		data,
		columns,
		getCoreRowModel: getCoreRowModel(),

		// Pagination Configuration
		manualPagination: true,
		rowCount: 10,
		onPaginationChange: setPagination,
		getPaginationRowModel: getPaginationRowModel(),

		// Sorting Configuration
		enableSortingRemoval: false,
		onSortingChange: setSorting,
		getSortedRowModel: getSortedRowModel(),

		// Filtering Configuration
		onColumnFiltersChange: setColumnFilters,
		getFilteredRowModel: getFilteredRowModel(),

		state: {
			sorting,
			pagination,
			columnFilters
		}
	});

	return (
		<div className="flex w-full flex-col items-start gap-4">
			<div className="flex w-full items-center justify-between gap-2">
				<div className="flex items-center gap-4">
					<StudentsTableFilterInput table={table} />

					<EducationLevelFilterPopover
						column={table.getColumn('STUDENT_EDUCATION_LEVEL')}
						title="Filter Education Level"
						educationLevels={educationLevels}
					/>
				</div>
				<AddStudentsDialog />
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
										className="relative h-12"
										key={row.id}
										data-state={
											row.getIsSelected() && 'selected'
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
				<DataTablePagination table={table} />
			</div>
		</div>
	);
};

export default StudentsDataTable;
