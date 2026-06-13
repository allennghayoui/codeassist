'use client';

import ActionButton from '@/components/action-button';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { CourseType, EducationLevelType } from '@/lib/types/entity-types';
import { useState } from 'react';
import { toast } from 'sonner';
import StudentsDataTable from './students-data-table/students-data-table';
import { columns } from './students-data-table/students-columns';
import { useCourseEditorStore } from '../../providers/course-editor-provider';
import { deleteCourse, saveCourse } from '@/app/(actions)/course-actions';
import CourseInstructorInformation from './course-instructor-information';
import CharacterCounter from '@/components/character-counter';

interface CourseEditorProps {
	course?: CourseType;
	educationLevels: EducationLevelType[];
}

const CourseEditor = ({ course, educationLevels }: CourseEditorProps) => {
	const DESCRIPTION_MAX_LENGTH = 255;

	const [characterCount, setCharacterCount] = useState<number | undefined>(
		course?.description.length || 0
	);

	const { students, instructor } = useCourseEditorStore(state => state);

	return (
		<div className="flex min-w-[42rem] flex-col items-center gap-10 xl:gap-0">
			<div className="flex w-full flex-col gap-4">
				<div className="flex w-full flex-col items-start gap-2">
					<label className="text-xl font-semibold text-foreground">
						Course Title <span className="text-red-600">*</span>
					</label>
					<Input
						className="bg-white text-base font-semibold text-foreground"
						type="text"
						name="title"
						defaultValue={course?.title}
						required
						placeholder="Title"
						form="saveCourseForm"
					/>
				</div>

				<div className="relative flex w-full flex-col items-start gap-2">
					<label className="text-xl font-semibold text-foreground">
						Description <span className="text-red-600">*</span>
					</label>
					<Textarea
						className="hidden-scrollbar max-h-20 min-h-20 resize-none border-none bg-white text-base font-semibold focus:outline-none"
						form="saveCourseForm"
						name="description"
						placeholder="Description"
						defaultValue={course?.description}
						maxLength={DESCRIPTION_MAX_LENGTH}
						required
						onChange={event =>
							setCharacterCount(event.target.value.length)
						}
					/>
					<CharacterCounter
						currentCharacterCount={characterCount}
						maxCharacterCount={DESCRIPTION_MAX_LENGTH}
					/>
				</div>

				<div className="relative flex w-full min-w-[42rem] flex-col items-start gap-2">
					<label className="text-xl font-semibold text-foreground">
						Instructor <span className="text-red-600">*</span>
					</label>

					<CourseInstructorInformation account={instructor} />
				</div>

				<div className="relative flex w-full min-w-[42rem] flex-col items-start gap-2">
					<label className="text-xl font-semibold text-foreground">
						Students <span className="text-red-600">*</span>
					</label>

					<StudentsDataTable
						columns={columns}
						data={students}
						educationLevels={educationLevels}
					/>
				</div>
			</div>

			<div className="flex flex-col items-center gap-6 xl:fixed xl:bottom-4 xl:right-10">
				<form
					action={async formData => {
						if (!instructor) {
							toast.error('An instructor must be selected.');
							return;
						}

						const studentEmails = students.map(
							student => student.email
						);

						formData.append(
							'studentEmails',
							JSON.stringify(studentEmails)
						);

						formData.append('instructorEmail', instructor.email);

						if (course) {
							formData.append('createdAt', course.createdAt);
						}

						const result = await saveCourse(
							formData,
							course?.courseId
						);

						if (result?.error) {
							toast.error(result.error);
							return;
						}

						toast.success(result.message);
					}}
					id="saveCourseForm"
				>
					<ActionButton
						variant={'default'}
						text="Save"
						disabledText="Saving..."
						formId="saveCourseForm"
					/>
				</form>

				{course && (
					<form
						id="deleteCourseForm"
						action={async () => {
							await deleteCourse(course.courseId!);
						}}
					>
						<ActionButton
							text="Delete"
							disabledText="Deleting..."
							formId="deleteCourseForm"
							askForConfirmation
						/>
					</form>
				)}
			</div>
		</div>
	);
};

export default CourseEditor;
