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
import AddInstructorDialog from './add-instructor-dialog';

interface CourseInstructorInformationProps {
	account?: AccountType;
}

const CourseInstructorInformation = ({
	account
}: CourseInstructorInformationProps) => {
	return (
		<div className="flex w-full flex-col items-end gap-4">
			<AddInstructorDialog />
			<Table className="rounded-md bg-white text-center text-foreground last:rounded-b-none">
				<TableHeader>
					<TableRow>
						<TableHead className="text-center">Name</TableHead>

						<TableHead className="text-center">Email</TableHead>

						<TableHead className="text-center">
							Education Level
						</TableHead>

						<TableHead className="text-center">Role</TableHead>
					</TableRow>
				</TableHeader>
				<TableBody>
					{account ? (
						<TableRow className="relative h-12">
							<TableCell>
								{formatFullName(
									account.firstName,
									account.lastName
								)}
							</TableCell>

							<TableCell>{account.email}</TableCell>

							<TableCell>{account.educationLevel.name}</TableCell>

							<TableCell>{account.role.name}</TableCell>
						</TableRow>
					) : (
						<TableRow>
							<TableCell
								colSpan={100}
								className="h-24 text-center"
							>
								No instructor selected.
							</TableCell>
						</TableRow>
					)}
				</TableBody>
			</Table>
		</div>
	);
};

export default CourseInstructorInformation;
