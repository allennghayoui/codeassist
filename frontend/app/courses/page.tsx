import {
	fetchAccountCourses,
	fetchInstitutionCourses
} from '@/lib/fetch-data/fetch-course';
import type { CourseType } from '@/lib/types/entity-types';
import { redirect, RedirectType } from 'next/navigation';
import {
	formatFullName,
	checkPermission,
	formatDateFromStringToLocalTimezone,
	DATE_FORMAT_ENUM
} from '@/lib/utils';
import Link from 'next/link';
import MainNavbar from '@/components/main-navbar/main-navbar';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import CourseDataTable from '@/components/course/course-data-table/course-data-table';
import { columns } from '@/components/course/course-data-table/course-columns';
import { SessionStoreProvider } from '@/components/providers/session-provider';
import { BookOpen } from 'lucide-react';

interface CoursesPageProps {
	searchParams: {
		page: number;
		sortId?: string;
		sortDir?: string;
		title?: string;
		instructor?: string;
	};
}

export default async function CoursesPage({ searchParams }: CoursesPageProps) {
	const session = await fetchSession();

	const hasManageCoursesPermission = checkPermission(
		'MANAGE_COURSES',
		session.role.permissions
	);

	if (hasManageCoursesPermission) {
		const { page, sortId, sortDir, title, instructor } = searchParams;

		if (!page || !sortId || !sortDir) {
			redirect(
				`?page=1&sortId=TITLE&sortDir=DESC${title ? `&title=${title}` : ''}${instructor ? `&instructor=${instructor}` : ''}`,
				RedirectType.replace
			);
		}

		const {
			courses,
			pageNumbers
		}: { courses: CourseType[]; pageNumbers: number[] } =
			await fetchInstitutionCourses(
				page,
				sortId,
				sortDir,
				title,
				instructor
			);

		return (
			<SessionStoreProvider initialSession={session}>
				<div className="flex h-full text-foreground">
					<MainNavbar />
					<div className="flex w-full flex-col gap-8 px-20 py-10">
						<div className="flex flex-col gap-1 border-b border-border pb-5">
							<h1 className="text-3xl font-bold tracking-tight">
								Courses
							</h1>
							<p className="text-sm text-muted-foreground">
								Manage your institution&apos;s courses.
							</p>
						</div>

						<div>
							<CourseDataTable
								columns={columns}
								data={courses}
								pageNumbers={pageNumbers}
								hasManageCoursesPermission={
									hasManageCoursesPermission
								}
							/>
						</div>
					</div>
				</div>
			</SessionStoreProvider>
		);
	}

	const { courses }: { courses: CourseType[] } = await fetchAccountCourses();

	return (
		<SessionStoreProvider initialSession={session}>
			<div className="flex h-full text-foreground">
				<MainNavbar />
				<div className="flex w-full flex-col gap-8 px-20 py-10">
					<div className="flex flex-col gap-1 border-b border-border pb-5">
						<h1 className="text-3xl font-bold tracking-tight">
							Courses
						</h1>
						<p className="text-sm text-muted-foreground">
							Courses you&apos;re enrolled in.
						</p>
					</div>
					{courses.length === 0 ? (
						<div className="flex flex-col items-center justify-center gap-2 rounded-lg border border-dashed border-border py-20 text-center">
							<BookOpen className="size-8 text-muted-foreground" />
							<p className="font-medium">No courses yet</p>
							<p className="text-sm text-muted-foreground">
								You haven&apos;t been enrolled in any courses.
							</p>
						</div>
					) : (
						<div className="flex flex-col gap-4">
							{courses.map(course => (
								<Link
									href={`/courses/${encodeURIComponent(`${course.title} ${course.courseId}`)}`}
									className="group flex items-center justify-between gap-4 rounded-lg border border-border bg-card px-6 py-5 shadow-sm transition-all hover:-translate-y-0.5 hover:border-primary/50 hover:shadow-md"
									key={course.courseId}
								>
									<div className="flex items-center gap-4">
										<span className="flex size-11 shrink-0 items-center justify-center rounded-md bg-primary/10 text-primary">
											<BookOpen className="size-5" />
										</span>
										<div>
											<h3 className="text-lg font-semibold text-foreground">
												{course.title}
											</h3>
											<p className="text-sm text-muted-foreground">
												Instructor:{' '}
												{formatFullName(
													course.instructor
														.firstName!,
													course.instructor.lastName!
												)}
											</p>
										</div>
									</div>
									<p className="text-sm text-muted-foreground">
										Created{' '}
										{formatDateFromStringToLocalTimezone(
											course.createdAt,
											DATE_FORMAT_ENUM.DD_MM_YYYY_hh_mm_A
										)}
									</p>
								</Link>
							))}
						</div>
					)}
				</div>
			</div>
		</SessionStoreProvider>
	);
}
