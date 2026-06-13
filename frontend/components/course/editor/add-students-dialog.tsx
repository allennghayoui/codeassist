'use client';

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
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Input } from '@/components/ui/input';
import { AccountType } from '@/lib/types/entity-types';
import { useState } from 'react';
import { useCourseEditorStore } from '../../providers/course-editor-provider';
import { getAccountBatch } from '@/app/(actions)/account-actions';
import { toast } from 'sonner';
import AccountSearch from './account-search';
import { Button } from '@/components/ui/button';

const AddStudentsDialog = () => {
	const [student, setStudent] = useState<AccountType | undefined>(undefined);
	const [isStudentSelected, setIsStudentSelected] = useState<boolean>(false);

	const [studentsCSVFile, setStudentsCSVFile] = useState<File | undefined>(
		undefined
	);

	const { students, instructor, addStudent } = useCourseEditorStore(
		state => state
	);

	const handleAddStudentBatch = async (formData: FormData) => {
		if (studentsCSVFile) {
			const result = await getAccountBatch(formData);

			if (result.error) {
				toast.error(result.error);
				return;
			}

			let studentsAddedCount = result.length;

			result.map((newStudent: AccountType) => {
				if (
					students.some(
						existingStudent =>
							existingStudent.email === newStudent.email
					)
				) {
					studentsAddedCount = studentsAddedCount - 1;
					return;
				}

				addStudent(newStudent);
			});

			setStudentsCSVFile(undefined);

			if (studentsAddedCount > 0) {
				toast.success(
					`Successfully added ${studentsAddedCount} student(s)`
				);
			} else {
				toast.warning('No new students to add');
			}
		}
	};

	return (
		<AlertDialog
			onOpenChange={open => {
				// Clear on open
				if (open) {
					setStudent(undefined);
					setStudentsCSVFile(undefined);
				}
			}}
		>
			<Button asChild variant={'default'}>
				<AlertDialogTrigger>Add Students</AlertDialogTrigger>
			</Button>
			<AlertDialogContent className="flex w-[60rem] flex-col gap-8 bg-card text-foreground">
				<AlertDialogHeader>
					<AlertDialogTitle>Add Student(s)</AlertDialogTitle>
					<AlertDialogDescription>
						You can search for a single student to add using their
						email address or upload a CSV file to add a batch of
						students
					</AlertDialogDescription>
				</AlertDialogHeader>
				<Tabs
					className="flex w-full flex-col items-center"
					defaultValue="studentSearch"
				>
					<TabsList className="w-full">
						<TabsTrigger className="w-full" value="studentSearch">
							Student Search
						</TabsTrigger>
						<TabsTrigger className="w-full" value="batch">
							CSV Upload
						</TabsTrigger>
					</TabsList>

					<TabsContent
						className="flex w-full flex-col justify-between gap-4"
						value="studentSearch"
					>
						Search for a student by their email.
						<AccountSearch
							account={student}
							setAccount={setStudent}
							isAccountSelected={isStudentSelected}
							setIsAccountSelected={setIsStudentSelected}
						/>
						<AlertDialogFooter>
							<AlertDialogCancel
								onClick={() => setStudentsCSVFile(undefined)}
							>
								Cancel
							</AlertDialogCancel>
							<AlertDialogAction
								className="bg-primary hover:bg-primary/90"
								form="studentSearchForm"
								disabled={!student || !isStudentSelected}
								onClick={() => {
									if (student && isStudentSelected) {
										if (
											students.some(
												existingStudent =>
													existingStudent.email ===
													student.email
											)
										) {
											toast.warning(
												'Student already added to this course.'
											);
											return;
										}

										addStudent(student);
										toast.success(
											`Successfully added 1 student`
										);
									} else {
										toast.error(
											'No student selected to add!'
										);
									}
								}}
							>
								Add Student
							</AlertDialogAction>
						</AlertDialogFooter>
					</TabsContent>

					<TabsContent
						className="flex w-full flex-col justify-between gap-20"
						value="batch"
					>
						<div className="flex flex-col gap-4">
							<p>
								Add batch of students by uploading a CSV file
								with the following columns:
							</p>
							<p className="mx-auto text-lg font-medium">
								Name, Email, Education Level, Role
							</p>
						</div>

						<form
							className="flex flex-col items-center"
							action={handleAddStudentBatch}
							id="addStudentBatchForm"
						>
							<div className="flex items-center gap-8">
								{studentsCSVFile && (
									<h3>Your file: {studentsCSVFile.name}</h3>
								)}
								<label
									className="cursor-pointer rounded-md bg-white px-2 py-1 text-sm font-medium hover:bg-white"
									htmlFor="studentsCSVFileInput"
								>
									Choose File
								</label>
							</div>
							<Input
								className="hidden"
								id="studentsCSVFileInput"
								type="file"
								accept=".csv"
								name="accountBatchCSVFile"
								form="addStudentBatchForm"
								onChange={event => {
									if (event.target.files) {
										setStudentsCSVFile(
											event.target.files[0]
										);
									}
								}}
								required
							/>
						</form>

						<AlertDialogFooter>
							<AlertDialogCancel
								onClick={() => setStudentsCSVFile(undefined)}
							>
								Cancel
							</AlertDialogCancel>
							<AlertDialogAction
								className="bg-primary hover:bg-primary/90"
								form="addStudentBatchForm"
								type="submit"
							>
								Add Students
							</AlertDialogAction>
						</AlertDialogFooter>
					</TabsContent>
				</Tabs>
			</AlertDialogContent>
		</AlertDialog>
	);
};

export default AddStudentsDialog;
