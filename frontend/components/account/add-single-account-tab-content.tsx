'use client';

import ActionButton from '../action-button';
import {
	Card,
	CardContent,
	CardDescription,
	CardFooter,
	CardHeader,
	CardTitle
} from '../ui/card';

interface AddSingleAccountTabContentProps {
	children: React.ReactNode;
}

const AddSingleAccountTabContent = ({
	children
}: AddSingleAccountTabContentProps) => {
	return (
		<Card className="flex flex-col border-2 bg-transparent">
			<CardHeader>
				<CardTitle>Add Single Account</CardTitle>
				<CardDescription className="text-foreground">
					You can add a single account by filling out the form below.
				</CardDescription>
			</CardHeader>

			<CardContent className="w-full">{children}</CardContent>

			<CardFooter className="flex flex-col items-center">
				<ActionButton
					text={'Add'}
					disabledText={'Adding...'}
					formId={'addAccountForm'}
				/>
			</CardFooter>
		</Card>
	);
};

export default AddSingleAccountTabContent;
