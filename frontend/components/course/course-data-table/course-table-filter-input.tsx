'use client';

import { Table } from '@tanstack/react-table';
import { Input } from '@/components/ui/input';
import { useEffect, useState } from 'react';
import { useDebounce } from '@/hooks/use-debounce';

interface CourseTableFilterInputProps<TData, TValue> {
	table: Table<TData>;
}

const CourseTableFilterInput = <TData, TValue>({
	table
}: CourseTableFilterInputProps<TData, TValue>) => {
	const [title, setTitle] = useState<string | undefined>(
		table.getColumn('title')?.getFilterValue() as string
	);

	const [instructorName, setInstructorName] = useState<string | undefined>(
		table.getColumn('instructor')?.getFilterValue() as string
	);

	const debouncedTitleValue = useDebounce(title, 200);
	const debouncedInstructorNameValue = useDebounce(instructorName, 200);

	useEffect(() => {
		table.getColumn('title')?.setFilterValue(debouncedTitleValue);
	}, [debouncedTitleValue]);

	useEffect(() => {
		table
			.getColumn('instructor')
			?.setFilterValue(debouncedInstructorNameValue);
	}, [debouncedInstructorNameValue]);

	return (
		<div className="flex items-center gap-10">
			<div className="flex flex-col items-start">
				<label>Course Title</label>
				<Input
					placeholder="Filter by title..."
					defaultValue={title}
					onChange={event =>
						setTitle(
							event.target.value === ''
								? undefined
								: event.target.value
						)
					}
					className="w-80 bg-white"
					name="courseTitleFilter"
				/>
			</div>

			<div className="flex flex-col items-start">
				<label>Instructor</label>
				<Input
					placeholder="Filter by instructor..."
					defaultValue={instructorName}
					onChange={event =>
						setInstructorName(
							event.target.value === ''
								? undefined
								: event.target.value
						)
					}
					className="w-80 bg-white"
					name="instructorNameFilter"
				/>
			</div>
		</div>
	);
};

export default CourseTableFilterInput;
