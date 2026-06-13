'use client';

import { EducationLevelType } from '@/lib/types/entity-types';
import {
	Table,
	TableBody,
	TableCell,
	TableHead,
	TableHeader,
	TableRow
} from '../ui/table';
import { useState } from 'react';
import EducationLevelForm from './education-level-form';
import {
	DropdownMenu,
	DropdownMenuContent,
	DropdownMenuItem,
	DropdownMenuLabel,
	DropdownMenuTrigger
} from '../ui/dropdown-menu';
import { Button } from '../ui/button';
import { MoreHorizontal } from 'lucide-react';
import {
	deleteEducationLevel,
	saveEducationLevel
} from '@/app/(actions)/education-level-actions';
import { toast } from 'sonner';
import {
	Dialog,
	DialogContent,
	DialogHeader,
	DialogTrigger,
	DialogTitle
} from '../ui/dialog';

interface EducationLevelTableProps {
	educationLevels: EducationLevelType[];
}

export const EducationLevelTable = ({
	educationLevels
}: EducationLevelTableProps) => {
	const [editEducationLevel, setEditEducationLevel] = useState<
		EducationLevelType | undefined
	>(undefined);

	const [dialogIsOpen, setDialogIsOpen] = useState<boolean>(false);

	const handleSaveEducationLevel = async (
		formData: FormData,
		educationLevelId?: number
	) => {
		const result = await saveEducationLevel(formData, educationLevelId);

		if (result?.error) {
			toast.error(result.error);
			return;
		}

		setEditEducationLevel(undefined);

		if (dialogIsOpen) {
			setDialogIsOpen(false);
		}

		toast.success(result.message);
	};

	const handleDeleteEducationLevel = async (educationLevelId: number) => {
		const result = await deleteEducationLevel(educationLevelId!);

		if (result?.error) {
			toast.error(result.error);
			return;
		}

		toast.success(result.message);
	};

	return (
		<div>
			<div className="flex flex-col items-center gap-10">
				<Table className="rounded-md bg-white text-foreground last:rounded-b-none">
					<TableHeader>
						<TableRow>
							<TableHead>Name</TableHead>
						</TableRow>
					</TableHeader>

					<TableBody>
						{educationLevels.map(educationLevel => (
							<TableRow key={educationLevel.educationLevelId}>
								{editEducationLevel?.educationLevelId !==
								educationLevel.educationLevelId ? (
									<TableCell className="flex items-center justify-between">
										{educationLevel.name}

										<DropdownMenu>
											<DropdownMenuTrigger asChild>
												<Button
													variant="ghost"
													className="size-8 p-0"
												>
													<span className="sr-only">
														Open menu
													</span>
													<MoreHorizontal className="size-4" />
												</Button>
											</DropdownMenuTrigger>

											<DropdownMenuContent
												className="bg-white text-foreground"
												align="end"
											>
												<DropdownMenuLabel>
													Actions
												</DropdownMenuLabel>

												<DropdownMenuItem
													onClick={() => {
														setEditEducationLevel(
															educationLevel
														);
													}}
													className="hover:bg-accent hover:text-accent-foreground"
												>
													Edit
												</DropdownMenuItem>

												<DropdownMenuItem
													onClick={() =>
														handleDeleteEducationLevel(
															educationLevel.educationLevelId!
														)
													}
													className="hover:bg-accent hover:text-accent-foreground"
												>
													Delete
												</DropdownMenuItem>
											</DropdownMenuContent>
										</DropdownMenu>
									</TableCell>
								) : (
									<TableCell className="bg-muted text-muted-foreground">
										<EducationLevelForm
											key={
												educationLevel.educationLevelId
											}
											educationLevel={educationLevel}
											onSave={formData =>
												handleSaveEducationLevel(
													formData,
													educationLevel.educationLevelId
												)
											}
										/>
									</TableCell>
								)}
							</TableRow>
						))}
					</TableBody>
				</Table>

				<Dialog
					open={dialogIsOpen}
					onOpenChange={open => setDialogIsOpen(open)}
				>
					<DialogTrigger asChild>
						<Button className="text-lg">
							+ New Education Level
						</Button>
					</DialogTrigger>

					<DialogContent className="w-[30rem]">
						<DialogHeader>
							<DialogTitle>New Education Level</DialogTitle>
						</DialogHeader>
						<EducationLevelForm onSave={handleSaveEducationLevel} />
					</DialogContent>
				</Dialog>
			</div>
		</div>
	);
};

export default EducationLevelTable;
