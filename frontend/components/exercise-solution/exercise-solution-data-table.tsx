'use client';

import {
	ColumnDef,
	ColumnFiltersState,
	flexRender,
	SortingState,
	getCoreRowModel,
	useReactTable,
	getFilteredRowModel
} from '@tanstack/react-table';

import {
	Table,
	TableBody,
	TableCell,
	TableHead,
	TableHeader,
	TableRow
} from '@/components/ui/table';
import DataTablePagination from '@/components/data-table-pagination';
import { useState } from 'react';
import { useRouter, useSearchParams } from 'next/navigation';

import ExerciseStatusFilterPopover from './exercise-status-filter-popover';
import {
	ExerciseFeedbackSummaryType,
	ExerciseSolutionType,
	ExerciseType
} from '@/lib/types/entity-types';
import { buildSearchParams } from '@/lib/utils';
import ExerciseFeedbackSummaryDialog from './exercise-feedback-summary-dialog';

type ExerciseSolutionRow = ExerciseSolutionType & { exercise: ExerciseType };

interface ExerciseSolutionDataTableProps<TValue> {
	columns: ColumnDef<ExerciseSolutionRow, TValue>[];
	data: ExerciseSolutionRow[];
	pageNumbers: (number | null)[];
	exerciseFeedbackSummary: ExerciseFeedbackSummaryType;
}

export const ExerciseSolutionDataTable = <TData, TValue>({
	columns,
	data,
	pageNumbers,
	exerciseFeedbackSummary
}: ExerciseSolutionDataTableProps<TValue>) => {
	const router = useRouter();
	const searchParams = useSearchParams();

	const initialSortId = searchParams.get('sortId') ?? 'SUBMITTED_ON';
	const initialSortDir = searchParams.get('sortDir') ?? 'DESC';
	const initialPageIndex = parseInt(searchParams.get('page') ?? '1');

	const [sorting, setSorting] = useState<SortingState>([
		{ id: initialSortId, desc: initialSortDir === 'DESC' }
	]);

	const [pagination, setPagination] = useState({
		pageIndex: initialPageIndex,
		pageSize: 10
	});

	const table = useReactTable({
		data,
		columns,
		getCoreRowModel: getCoreRowModel(),
		getFilteredRowModel: getFilteredRowModel(),

		// Pagination Configuration
		onPaginationChange: updater => {
			const newPaginationValue =
				updater instanceof Function ? updater(pagination) : updater;

			const parameters = {
				sortId: sorting[0].id,
				sortDir: sorting[0].desc ? 'DESC' : 'ASC',
				page: newPaginationValue.pageIndex
			};

			const queryParameters = buildSearchParams(parameters);

			router.replace(queryParameters);
			setPagination(updater);
		},
		manualPagination: true,
		rowCount: 10,

		// Sorting Configuration
		enableSortingRemoval: false,
		onSortingChange: updater => {
			const newSortingValue =
				updater instanceof Function ? updater(sorting) : updater;

			const parameters = {
				sortId: newSortingValue[0].id,
				sortDir: newSortingValue[0].desc ? 'DESC' : 'ASC',
				page: pagination.pageIndex
			};

			const queryParameters = buildSearchParams(parameters);

			router.replace(queryParameters);

			setSorting(updater);
		},
		manualSorting: true,

		state: {
			sorting,
			pagination
		}
	});

	return (
		<div className="flex w-full flex-col items-start gap-4">
			<div className="flex w-full items-center justify-between">
				<ExerciseStatusFilterPopover
					column={table.getColumn('exerciseStatusName')}
					title="Status"
				/>

				<ExerciseFeedbackSummaryDialog
					exerciseFeedbackSummary={exerciseFeedbackSummary}
				/>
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
				<DataTablePagination table={table} pageNumbers={pageNumbers} />
			</div>
		</div>
	);
};

export default ExerciseSolutionDataTable;
