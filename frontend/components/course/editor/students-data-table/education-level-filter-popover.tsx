import { Column } from '@tanstack/react-table';
import { EducationLevelType } from '@/lib/types/entity-types';
import FilterPopover, { FilterOption } from '@/components/filter-popover';

interface EducationLevelFilterPopoverProps<TData, TValue> {
	column?: Column<TData, TValue>;
	title?: string;
	educationLevels: EducationLevelType[];
}

const EducationLevelFilterPopover = <TData, TValue>({
	column,
	title,
	educationLevels
}: EducationLevelFilterPopoverProps<TData, TValue>) => {
	const educationLevelOptions: FilterOption[] = educationLevels.map(
		educationLevel => ({
			label: educationLevel.name,
			value: educationLevel.name
		})
	);
	return (
		<FilterPopover
			column={column}
			title={title}
			options={educationLevelOptions}
		/>
	);
};

export default EducationLevelFilterPopover;
