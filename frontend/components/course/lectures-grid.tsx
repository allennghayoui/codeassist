'use client';

import Link from 'next/link';

import LectureCard from './lecture-card';

import type { CourseType, LectureType } from '@/lib/types/entity-types';
import { buildMetadataURI, checkPermission } from '@/lib/utils';
import { useSessionStore } from '../providers/session-provider';

interface LecturesGridProps {
	course: CourseType;
	lectures: LectureType[];
}

const LecturesGrid = ({ course, lectures }: LecturesGridProps) => {
	const { session } = useSessionStore(state => state);

	const hasAuthorCoursePermission = checkPermission(
		'AUTHOR_COURSE',
		session?.role.permissions
	);

	const isCourseInstructor =
		session?.accountId === course.instructor.accountId;

	const courseURI = buildMetadataURI(course.title, course.courseId!);

	return (
		<div className="flex flex-col items-center gap-20">
			<div className="grid grid-cols-3 gap-x-40 gap-y-10">
				{lectures.map(lecture => {
					const lectureURI = buildMetadataURI(
						lecture.name,
						lecture.lectureId!
					);
					return (
						<Link
							href={`/courses/${courseURI}/lectures/${lectureURI}`}
							className="min-w-80 bg-white px-6 py-4 duration-300 hover:scale-105 hover:drop-shadow-lg"
							key={lecture.lectureId}
						>
							<LectureCard name={lecture.name} />
						</Link>
					);
				})}
			</div>

			{lectures.length === 0 && (
				<div>
					<p>No exercises available.</p>
				</div>
			)}

			{hasAuthorCoursePermission && isCourseInstructor && (
				<Link
					href={`/courses/${courseURI}/lectures/new`}
					className="bg-primary px-4 py-2 text-xl font-bold text-white drop-shadow-lg duration-200 hover:bg-primary/90"
				>
					+ New Lecture
				</Link>
			)}
		</div>
	);
};

export default LecturesGrid;
