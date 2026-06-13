'use client';

import { addAccountBatch } from '@/app/(actions)/account-actions';
import { useState } from 'react';
import { toast } from 'sonner';
import { Input } from '../ui/input';
import {
	Card,
	CardContent,
	CardDescription,
	CardFooter,
	CardHeader,
	CardTitle
} from '../ui/card';
import ActionButton from '../action-button';

const AddAccountBatchTabContent = () => {
	const [accountCSVFile, setAccountCSVFile] = useState<File | undefined>(
		undefined
	);

	const handleAddStudentBatch = async (formData: FormData) => {
		if (accountCSVFile) {
			const result = await addAccountBatch(formData);

			if (result.error) {
				toast.error(result.error);
				return;
			}

			setAccountCSVFile(undefined);
		}
	};

	return (
		<Card className="flex flex-col gap-4 border-2 bg-transparent">
			<CardHeader>
				<CardTitle>Add Account Batch</CardTitle>
				<CardDescription className="flex flex-col gap-2 text-foreground">
					<p>
						You can add a batch of accounts by uploading a CSV file
						with the following column headers:
					</p>
					<p className="font-semibold">
						FIRST NAME, LAST NAME, DATE OF BIRTH{' '}
						<span className="text-lg text-foreground">*</span>, EMAIL,
						TEMPORARY PASSWORD, EDUCATION LEVEL, ROLE
					</p>
					<p>
						<span className="text-lg text-red-600">*</span> Date of
						birth format: YYYY-MM-DD
					</p>
				</CardDescription>
			</CardHeader>

			<CardContent className="flex flex-col items-center">
				<div className="flex items-center gap-8">
					{accountCSVFile && (
						<h3>Your file: {accountCSVFile.name}</h3>
					)}
					<label
						className="cursor-pointer rounded-md bg-white px-2 py-1 text-sm font-medium hover:bg-white"
						htmlFor="accountCSVFileInput"
					>
						Choose File
					</label>
				</div>
				<Input
					required
					className="hidden"
					id="accountCSVFileInput"
					type="file"
					accept=".csv"
					name="accountBatchCSVFile"
					form="addAccountBatchForm"
					onChange={event => {
						if (event.target.files) {
							setAccountCSVFile(event.target.files[0]);
						}
					}}
				/>
			</CardContent>

			<CardFooter className="flex flex-col items-center">
				<form
					className="flex flex-col items-center"
					action={handleAddStudentBatch}
					id="addAccountBatchForm"
				>
					<ActionButton
						text={'Add'}
						disabledText={'Adding...'}
						formId={'addAccountBatchForm'}
					/>
				</form>
			</CardFooter>
		</Card>
	);
};

export default AddAccountBatchTabContent;
