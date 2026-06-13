'use client';

import { Table } from '@tanstack/react-table';
import { Input } from '@/components/ui/input';
import { useDebounce } from '@/hooks/use-debounce';
import { useEffect, useState } from 'react';

interface AccountsTableFilterInputProps<TData> {
	table: Table<TData>;
}

const AccountsTableFilterInput = <TData,>({
	table
}: AccountsTableFilterInputProps<TData>) => {
	const [name, setName] = useState<string | undefined>(
		table.getColumn('name')?.getFilterValue() as string
	);

	const debouncedValue = useDebounce(name, 200);

	useEffect(() => {
		table.getColumn('name')?.setFilterValue(debouncedValue);
	}, [debouncedValue]);

	return (
		<div className="flex items-end justify-between">
			<div className="flex flex-col items-start">
				<label>Name</label>
				<Input
					placeholder="Filter by name..."
					defaultValue={name}
					onChange={event => {
						setName(
							event.target.value === ''
								? undefined
								: event.target.value
						);
					}}
					className="w-80 bg-white"
					name="accountNameFilter"
				/>
			</div>
		</div>
	);
};

export default AccountsTableFilterInput;
