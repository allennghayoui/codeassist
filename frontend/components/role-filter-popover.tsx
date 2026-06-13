import { Column } from '@tanstack/react-table';
import { RoleType } from '@/lib/types/entity-types';
import FilterPopover, { FilterOption } from './filter-popover';

interface RoleFilterPopoverProps<TData, TValue> {
	column?: Column<TData, TValue>;
	title?: string;
	roles: RoleType[];
}

const RoleFilterPopover = <TData, TValue>({
	column,
	title,
	roles
}: RoleFilterPopoverProps<TData, TValue>) => {
	const roleOptions: FilterOption[] = roles.map(role => ({
		label: role.name,
		value: role.name
	}));

	return (
		<FilterPopover column={column} options={roleOptions} title={title} />
	);
};

export default RoleFilterPopover;
