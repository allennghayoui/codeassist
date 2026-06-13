'use client';

import { LectureType } from '@/lib/types/entity-types';
import { Input } from '../ui/input';
import { deleteFile } from '@/app/(actions)/file-upload-actions';
import { toast } from 'sonner';
import { deleteLecture, saveLecture } from '@/app/(actions)/lecture-actions';
import { Skeleton } from '../ui/skeleton';
import { useUploadFile } from './useUploadFile';
import ActionButton from '@/components/action-button';

interface LectureEditorProps {
	lecture?: LectureType;
	courseURI: string;
}

const LectureEditor = ({ lecture, courseURI }: LectureEditorProps) => {
	const {
		file,
		fileURI: lectureSlidesUri,
		uploadFile,
		setFile
	} = useUploadFile('lectureSlidesUploader', lecture?.lectureSlidesUri);

	const saveLectureAction = async (formData: FormData) => {
		if (lectureSlidesUri) {
			if (file) {
				// delete the old file from remote storage
				await deleteFile(lecture?.lectureSlidesUri);

				const uploadedFile = await uploadFile(file);

				formData.set('lectureSlidesUri', uploadedFile?.url as string);
			}

			const result = await saveLecture(formData, courseURI, lecture);

			if (result.error) {
				toast.error(result.error);
				return;
			}

			toast.success(result.message);
		}
	};

	return (
		<div className="flex w-[65rem] flex-col items-center gap-10">
			<div className="flex w-full flex-col items-start gap-2">
				<label className="text-xl font-medium text-foreground">
					Lecture Name
				</label>
				<p className="text-sm">
					<span className="text-red-600">* </span>
					PDF is the only accepted format
				</p>

				<div className="flex w-full items-center gap-20">
					<Input
						className="bg-white text-lg font-semibold text-foreground"
						form="saveLectureForm"
						name="lectureName"
						defaultValue={lecture?.name}
						placeholder="Name"
						required
					/>

					<label
						className="w-40 rounded-md bg-primary px-4 py-2 text-center text-white hover:cursor-pointer"
						htmlFor="lectureSlidesUploadInput"
					>
						Upload file
					</label>
					<Input
						onChange={event => {
							if (event.target.files) {
								setFile(event.target.files[0]);
							}
						}}
						id="lectureSlidesUploadInput"
						className="hidden"
						type="file"
						accept=".pdf"
						form="saveLectureForm"
					/>
				</div>
			</div>

			{lectureSlidesUri ? (
				<iframe
					src={lectureSlidesUri}
					className="h-[60rem] w-full"
				></iframe>
			) : (
				<Skeleton className="flex h-[30rem] w-full animate-none items-center justify-center">
					Lecture slides will appear here when you upload a file.
				</Skeleton>
			)}

			<div className="fixed bottom-4 right-10 flex flex-col items-center gap-6">
				<form id="saveLectureForm" action={saveLectureAction}>
					<ActionButton
						text="Save"
						disabledText={'Saving...'}
						formId="saveLectureForm"
					/>
				</form>

				{lecture?.lectureId && (
					<form
						id="deleteLectureForm"
						action={async () => {
							await deleteLecture(courseURI, lecture);
						}}
					>
						<ActionButton
							text="Delete"
							disabledText="Deleting..."
							formId="deleteLectureForm"
							askForConfirmation
						/>
					</form>
				)}
			</div>
		</div>
	);
};

export default LectureEditor;
