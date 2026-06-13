import {
	AlertDialog,
	AlertDialogAction,
	AlertDialogCancel,
	AlertDialogContent,
	AlertDialogDescription,
	AlertDialogFooter,
	AlertDialogHeader,
	AlertDialogTitle,
	AlertDialogTrigger
} from '@/components/ui/alert-dialog';
import { AccountType } from '@/lib/types/entity-types';
import { useState } from 'react';
import { toast } from 'sonner';
import { useCourseEditorStore } from '../../providers/course-editor-provider';
import AccountSearch from './account-search';
import { Button } from '@/components/ui/button';

const AddInstructorDialog = () => {
	const [instructor, setInstructor] = useState<AccountType | undefined>(
		undefined
	);
	const [isInstructorSelected, setIsInstructorSelected] =
		useState<boolean>(false);

	const { addInstructor } = useCourseEditorStore(state => state);

	return (
		<AlertDialog
			onOpenChange={() => {
				setInstructor(undefined);
				setIsInstructorSelected(false);
			}}
		>
			<Button asChild variant={'default'}>
				<AlertDialogTrigger>Select Instructor</AlertDialogTrigger>
			</Button>

			<AlertDialogContent className="flex w-[60rem] flex-col gap-8 bg-card text-foreground">
				<AlertDialogHeader>
					<AlertDialogTitle>Add Instructor</AlertDialogTitle>
					<AlertDialogDescription>
						Search for an instructor by their email.
					</AlertDialogDescription>
				</AlertDialogHeader>

				<AccountSearch
					account={instructor}
					setAccount={setInstructor}
					isAccountSelected={isInstructorSelected}
					setIsAccountSelected={setIsInstructorSelected}
				/>

				<AlertDialogFooter>
					<AlertDialogCancel>Cancel</AlertDialogCancel>

					<AlertDialogAction
						className="bg-primary hover:bg-primary/90"
						form="instructorSearchForm"
						disabled={!instructor || !isInstructorSelected}
						onClick={() => {
							if (instructor && isInstructorSelected) {
								addInstructor(instructor);
							} else {
								toast.error('No instructor selected to add!');
								return;
							}
						}}
					>
						Add Instructor
					</AlertDialogAction>
				</AlertDialogFooter>
			</AlertDialogContent>
		</AlertDialog>
	);
};

export default AddInstructorDialog;
