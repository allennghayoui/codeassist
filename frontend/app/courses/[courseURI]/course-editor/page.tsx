import { fetchSession } from '@/lib/fetch-data/fetch-session';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import { CourseType } from '@/lib/types/entity-types';
import { fetchCourse } from '@/lib/fetch-data/fetch-course';
import {
	buildMetadataURI,
	checkPermission,
	extractMetadataFromURI
} from '@/lib/utils';
import { redirect, RedirectType } from 'next/navigation';
import { fetchEducationLevels } from '@/lib/fetch-data/fetch-education-level';
import { CourseEditorStoreProvider } from '@/components/providers/course-editor-provider';
import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Suspense } from 'react';
import CourseEditor from '@/components/course/editor/course-editor';

interface CourseEditorPageProps {
	params: {
		courseURI: string;
	};
	searchParams: {
		page: number;
		sortId: string;
		sortDir: string;
		filters: string;
	};
}

export default async function CourseEditorPage({
	params,
	searchParams
}: CourseEditorPageProps) {
	const session = await fetchSession();

	const { id: courseId } = extractMetadataFromURI(params.courseURI);

	const course: CourseType = await fetchCourse(courseId);

	const { page, sortId, sortDir } = searchParams;

	if (!page || !sortId || !sortDir) {
		redirect(
			`?page=1&sortId=STUDENT_NAME&sortDir=DESC`,
			RedirectType.replace
		);
	}

	const educationLevels = await fetchEducationLevels();

	const hasUpdateExercisePermission = checkPermission(
		'AUTHOR_COURSE',
		session?.role.permissions
	);

	const hasUpdateLecturePermission = checkPermission(
		'AUTHOR_COURSE',
		session?.role.permissions
	);

	return (
		<div className="flex w-full flex-col items-center gap-10 px-10 py-8 lg:px-20">
			<h1 className="flex w-full flex-col items-center text-5xl font-bold text-foreground">
				Course Editor
			</h1>
			<div className="flex w-full min-w-[42rem] flex-col gap-4 xl:px-40">
				<div className="flex flex-col gap-2">
					<Breadcrumb className="flex w-full items-start">
						<BreadcrumbList className="text-lg text-foreground">
							<BreadcrumbItem>
								<BreadcrumbLink href="/courses">
									Courses
								</BreadcrumbLink>
							</BreadcrumbItem>

							<BreadcrumbSeparator />

							<BreadcrumbItem>
								<BreadcrumbPage>{course.title}</BreadcrumbPage>
							</BreadcrumbItem>
						</BreadcrumbList>
					</Breadcrumb>

					{(hasUpdateExercisePermission ||
						hasUpdateLecturePermission) && (
						<div className="flex w-full justify-end">
							<Button
								className="flex w-fit"
								asChild
								variant={'default'}
							>
								<Link
									href={`/courses/${buildMetadataURI(course?.title!, course?.courseId!)}/content-editor`}
								>
									Edit Course Content
								</Link>
							</Button>
						</div>
					)}
				</div>

				<CourseEditorStoreProvider
					initialStudents={course.students}
					initialInstructor={course.instructor}
				>
					<Suspense fallback={'Loading...'}>
						{session.institution.institutionId && (
							<CourseEditor
								course={course}
								educationLevels={educationLevels}
							/>
						)}
					</Suspense>
				</CourseEditorStoreProvider>
			</div>
		</div>
	);
}
