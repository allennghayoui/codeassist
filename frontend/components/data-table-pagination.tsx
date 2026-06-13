'use client';

import { Table } from '@tanstack/react-table';
import {
	Pagination,
	PaginationContent,
	PaginationEllipsis,
	PaginationItem,
	PaginationLink,
	PaginationNext,
	PaginationPrevious
} from '@/components/ui/pagination';

interface DataTablePaginationProps<TData> {
	pageNumbers?: (number | null)[];
	table: Table<TData>;
}

export const DataTablePagination = <TData,>({
	table,
	pageNumbers = Array.from(
		{ length: table.getPageCount() },
		(_, index) => index + 1
	)
}: DataTablePaginationProps<TData>) => {
	const page = table.getState().pagination.pageIndex;
	const sortId = table.getState().sorting[0].id;
	const sortDir = table.getState().sorting[0].desc ? 'DESC' : 'ASC';
	const filters = table.getState().globalFilter;

	if (!pageNumbers) return null;

	return (
		<Pagination className="w-[30rem]">
			<PaginationContent className="flex w-full items-center justify-between">
				<PaginationItem>
					{page > 1 && (
						<PaginationPrevious
							className="cursor-pointer"
							onClick={() => table.previousPage()}
						/>
					)}
				</PaginationItem>
				<div className="flex items-center gap-4">
					{pageNumbers.map((number, index) =>
						number ? (
							<PaginationItem key={index}>
								<PaginationLink
									isActive={number === page}
									href={
										number !== page
											? `?page=${number}&sortId=${sortId}&sortDir=${sortDir}${filters ? `&filters=${filters}` : ''}`
											: '#'
									}
									aria-disabled={number === page}
								>
									{number}
								</PaginationLink>
							</PaginationItem>
						) : (
							<PaginationEllipsis key={index} />
						)
					)}
				</div>
				<PaginationItem>
					{page < pageNumbers[pageNumbers.length - 1]! && (
						<PaginationNext
							className="cursor-pointer"
							onClick={() => table.nextPage()}
						/>
					)}
				</PaginationItem>
			</PaginationContent>
		</Pagination>
	);
};

export default DataTablePagination;
