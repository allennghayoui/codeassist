import { Checkbox } from '@/components/ui/checkbox';
import {
	Table,
	TableBody,
	TableCell,
	TableHead,
	TableHeader,
	TableRow
} from '@/components/ui/table';
import { AccountType } from '@/lib/types/entity-types';
import { formatFullName } from '@/lib/utils';

interface AccountSearchResultTableProps {
	account: AccountType;
	isAccountSelected?: boolean;
	onChangeAccountSelection: () => void;
}

const AccountSearchResultTable = ({
	account,
	isAccountSelected,
	onChangeAccountSelection
}: AccountSearchResultTableProps) => {
	return (
		<Table>
			<TableHeader>
				<TableRow>
					<TableHead>Add</TableHead>
					<TableHead>Name</TableHead>

					<TableHead>Email</TableHead>

					<TableHead>Education Level</TableHead>

					<TableHead>Role</TableHead>
				</TableRow>
			</TableHeader>

			<TableBody>
				<TableRow>
					<TableCell>
						<Checkbox
							checked={isAccountSelected}
							onCheckedChange={onChangeAccountSelection}
						/>
					</TableCell>
					<TableCell>
						{formatFullName(account.firstName, account.lastName)}
					</TableCell>

					<TableCell>{account.email}</TableCell>

					<TableCell>{account.educationLevel.name}</TableCell>

					<TableCell>{account.role.name}</TableCell>
				</TableRow>
			</TableBody>
		</Table>
	);
};

export default AccountSearchResultTable;
