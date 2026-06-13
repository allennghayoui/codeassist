import LectureEditor from '@/components/lecture/lecture-editor';
import {
	fetchCourseLectures,
	fetchLecture
} from '@/lib/fetch-data/fetch-lecture';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import type { ExerciseType, LectureType } from '@/lib/types/entity-types';
import { checkPermission, extractMetadataFromURI } from '@/lib/utils';
import { Suspense } from 'react';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import Lecture from '@/components/lecture/lecture';
import CourseContentNav from '@/components/course/course-content-nav';
import CourseContentNavItems from '@/components/course/course-content-nav-items';
import { fetchCourseExercises } from '@/lib/fetch-data/fetch-exercise';

interface LecturePageProps {
	params: {
		lectureURI: string;
		courseURI: string;
	};
}

export default async function LecturePage({ params }: LecturePageProps) {
	const session = await fetchSession();

	const { id: lectureId, name: lectureName } = extractMetadataFromURI(
		params.lectureURI
	);

	const lecture: LectureType = await fetchLecture(lectureId);

	const hasUpdateEditorPermission = checkPermission(
		'AUTHOR_COURSE',
		session.role.permissions
	);

	if (hasUpdateEditorPermission) {
		const { name: courseTitle } = extractMetadataFromURI(params.courseURI);

		return (
			<div className="flex flex-col items-center gap-10 py-10">
				<h1 className="text-5xl font-bold text-foreground">
					Lecture Editor
				</h1>
				<div className="flex flex-col items-start gap-8">
					<Breadcrumb className="flex w-full items-start">
						<BreadcrumbList className="text-lg text-foreground">
							<BreadcrumbItem>
								<BreadcrumbLink href="/courses">
									Courses
								</BreadcrumbLink>
							</BreadcrumbItem>

							<BreadcrumbSeparator />

							<BreadcrumbItem>
								<BreadcrumbLink
									href={`/courses/${params.courseURI}`}
								>
									{courseTitle}
								</BreadcrumbLink>
							</BreadcrumbItem>

							<BreadcrumbSeparator />

							<BreadcrumbItem>
								<BreadcrumbPage>{lectureName}</BreadcrumbPage>
							</BreadcrumbItem>
						</BreadcrumbList>
					</Breadcrumb>

					<Suspense fallback={'Loading...'}>
						<LectureEditor
							courseURI={params.courseURI}
							lecture={lecture}
						/>
					</Suspense>
				</div>
			</div>
		);
	}

	const { id: courseId } = extractMetadataFromURI(params.courseURI);

	const exercises: ExerciseType[] = await fetchCourseExercises(courseId);

	const lectures: LectureType[] = await fetchCourseLectures(courseId);

	return (
		<>
			<CourseContentNav>
				<CourseContentNavItems
					exercises={exercises}
					lectures={lectures}
				/>
			</CourseContentNav>
			<div className="flex flex-col items-center gap-10 pb-4 pt-10">
				<h1 className="text-5xl font-bold text-foreground">
					{lecture.name}
				</h1>
				<div className="flex h-[52rem] w-[65rem] flex-col items-start gap-8">
					<Lecture lecture={lecture} />
				</div>
			</div>
		</>
	);
}
