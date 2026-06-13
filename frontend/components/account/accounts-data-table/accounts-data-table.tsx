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
import { AccountType, RoleType } from '@/lib/types/entity-types';
import {
	buildAccountFilters,
	buildFilters,
	buildSearchParams,
	checkPermission
} from '@/lib/utils';
import DataTablePagination from '@/components/data-table-pagination';
import AccountsTableFilterInput from './accounts-table-filter-input';
import RoleFilterPopover from '@/components/role-filter-popover';
import { Button } from '@/components/ui/button';
import Link from 'next/link';
import { useSessionStore } from '@/components/providers/session-provider';

interface AccountsDataTableProps<TData, TValue> {
	columns: ColumnDef<TData, TValue>[];
	data: TData[];
	pageNumbers: (number | null)[];
	roles: RoleType[];
}

const AccountsDataTable = <TData extends AccountType, TValue>({
	columns,
	data,
	pageNumbers,
	roles
}: AccountsDataTableProps<TData, TValue>) => {
	const router = useRouter();
	const searchParams = useSearchParams();

	const initialSortId = searchParams.get('sortId') ?? 'NAME';
	const initialSortDir = searchParams.get('sortDir') ?? 'ASC';
	const initialPageIndex = parseInt(searchParams.get('page') ?? '1');

	const [sorting, setSorting] = useState<SortingState>([
		{ id: initialSortId, desc: initialSortDir === 'DESC' }
	]);

	const [pagination, setPagination] = useState<PaginationState>({
		pageIndex: initialPageIndex,
		pageSize: 10
	});

	const [columnFilters, setColumnFilters] = useState<ColumnFiltersState>([
		{ id: 'role', value: '' },
		{ id: 'name', value: '' }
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
					buildAccountFilters,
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
					buildAccountFilters,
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
				buildAccountFilters,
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

	const { session } = useSessionStore(state => state);

	const hasCreateAccountPermissions = checkPermission(
		'MANAGE_USERS',
		session?.role.permissions
	);

	return (
		<div className="flex flex-col items-start gap-4">
			<div className="flex w-full flex-col items-start justify-between gap-4 lg:items-end xl:flex-row">
				<div className="flex w-full items-end gap-4">
					<AccountsTableFilterInput table={table} />

					<RoleFilterPopover
						column={table.getColumn('role')}
						title="Filter Role"
						roles={roles}
					/>
				</div>

				{hasCreateAccountPermissions && (
					<div className="flex w-full items-center justify-between gap-4 xl:justify-end">
						<Button variant={'default'} asChild>
							<Link href={'/accounts/education-levels'}>
								Edit Education Levels
							</Link>
						</Button>

						<Button variant={'default'} asChild>
							<Link href={'/accounts/roles'}>Edit Roles</Link>
						</Button>

						<Button variant={'default'} asChild>
							<Link href={'/accounts/new'}>Add Account</Link>
						</Button>
					</div>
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

export default AccountsDataTable;
