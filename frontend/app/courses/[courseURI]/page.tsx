import { fetchCourse } from '@/lib/fetch-data/fetch-course';
import type {
	CourseType,
	ExerciseType,
	LectureType
} from '@/lib/types/entity-types';
import { redirect } from 'next/navigation';
import { checkPermission, cn, extractMetadataFromURI } from '@/lib/utils';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import { SessionStoreProvider } from '@/components/providers/session-provider';
import LecturesGrid from '@/components/course/lectures-grid';
import ExercisesGrid from '@/components/course/exercises-grid';
import { fetchCourseLectures } from '@/lib/fetch-data/fetch-lecture';
import { fetchCourseExercises } from '@/lib/fetch-data/fetch-exercise';

interface CoursePageProps {
	params: {
		courseURI: string;
	};
}

export default async function CoursePage({ params }: CoursePageProps) {
	const session = await fetchSession();

	const hasManageCoursesPermission = checkPermission(
		'MANAGE_COURSES',
		session.role.permissions
	);

	if (hasManageCoursesPermission) {
		redirect(`/courses/${params.courseURI}/course-editor`);
	}

	const { id: courseId } = extractMetadataFromURI(params.courseURI);

	const course: CourseType = await fetchCourse(courseId);
	const lectures: LectureType[] = await fetchCourseLectures(courseId);
	const exercises: ExerciseType[] = await fetchCourseExercises(courseId);

	return (
		<SessionStoreProvider initialSession={session}>
			<div className="flex h-full flex-col items-center gap-10 py-8 text-foreground">
				<h1 className="text-5xl font-black">{course.title}</h1>
				<div className="flex h-full flex-col items-center px-60">
					<div className="flex w-full flex-col items-start gap-8">
						<p className="text-lg font-medium">
							{course.description}
						</p>
						<div className="flex w-full">
							<Breadcrumb>
								<BreadcrumbList className="text-lg text-foreground">
									<BreadcrumbItem>
										<BreadcrumbLink href="/courses">
											Courses
										</BreadcrumbLink>
									</BreadcrumbItem>
									<BreadcrumbSeparator />
									<BreadcrumbItem>
										<BreadcrumbPage>
											{course.title}
										</BreadcrumbPage>
									</BreadcrumbItem>
								</BreadcrumbList>
							</Breadcrumb>
						</div>
					</div>
					<div
						className={cn(
							'flex h-full flex-col justify-between gap-20',
							{ 'gap-40': lectures.length === 0 }
						)}
					>
						<div className="flex h-full flex-col items-center justify-between">
							<div className="flex flex-col items-center gap-10">
								<h2 className="text-4xl font-bold">Lectures</h2>
								<LecturesGrid
									course={course}
									lectures={lectures}
								/>
							</div>
						</div>
						<div className="flex h-full flex-col items-center justify-between">
							<div className="flex h-full flex-col items-center gap-10">
								<h2 className="text-4xl font-bold">
									Exercises
								</h2>
								<ExercisesGrid
									course={course}
									exercises={exercises}
								/>
							</div>
						</div>
					</div>
				</div>
			</div>
		</SessionStoreProvider>
	);
}
