import { Column } from '@tanstack/react-table';
import { EXERCISE_STATUS_ENUM } from '@/lib/types/entity-types';
import FilterPopover, { FilterOption } from '../filter-popover';

interface ExerciseStatusFilterPopoverProps<TData, TValue> {
	column?: Column<TData, TValue>;
	title?: string;
}

const ExerciseStatusFilterPopover = <TData, TValue>({
	column,
	title
}: ExerciseStatusFilterPopoverProps<TData, TValue>) => {
	const statusOptions: FilterOption[] = Object.values(
		EXERCISE_STATUS_ENUM
	).map(status => ({
		label: status,
		value: status
	}));

	return (
		<FilterPopover column={column} title={title} options={statusOptions} />
	);
};

export default ExerciseStatusFilterPopover;
