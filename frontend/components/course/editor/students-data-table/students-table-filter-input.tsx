'use client';

import { Table } from '@tanstack/react-table';
import { Input } from '@/components/ui/input';

interface StudentsTableFilterInputProps<TData> {
	table: Table<TData>;
}

const StudentsTableFilterInput = <TData,>({
	table
}: StudentsTableFilterInputProps<TData>) => {
	return (
		<div className="flex items-end gap-6 text-foreground">
			<Input
				placeholder="Filter by name..."
				value={
					(table
						.getColumn('STUDENT_NAME')
						?.getFilterValue() as string) ?? ''
				}
				onChange={event =>
					table
						.getColumn('STUDENT_NAME')
						?.setFilterValue(event.target.value)
				}
				className="w-80 bg-white"
				name="studentNameFilter"
			/>
		</div>
	);
};

export default StudentsTableFilterInput;
