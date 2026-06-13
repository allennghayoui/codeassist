import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { redirect } from 'next/navigation';
import { Suspense } from 'react';

import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';

import CourseEditor from '@/components/course/editor/course-editor';
import { checkPermission } from '@/lib/utils';
import { CourseEditorStoreProvider } from '@/components/providers/course-editor-provider';
import { fetchEducationLevels } from '@/lib/fetch-data/fetch-education-level';

export default async function CourseNewPage() {
	const session = await fetchSession();

	const hasManageCoursesPermission = checkPermission(
		'MANAGE_COURSES',
		session?.role.permissions
	);

	if (!hasManageCoursesPermission) redirect(`/`);

	const educationLevels = await fetchEducationLevels();

	return (
		<div className="flex min-w-[42rem] flex-col items-center gap-10 px-20 py-8">
			<h1 className="text-5xl font-bold text-foreground">
				Course Editor
			</h1>
			<div className="flex w-full flex-col gap-8 px-40">
				<Breadcrumb className="flex w-full items-start">
					<BreadcrumbList className="text-lg text-foreground">
						<BreadcrumbItem>
							<BreadcrumbLink href="/courses">
								Courses
							</BreadcrumbLink>
						</BreadcrumbItem>

						<BreadcrumbSeparator />

						<BreadcrumbItem>
							<BreadcrumbPage>New Course</BreadcrumbPage>
						</BreadcrumbItem>
					</BreadcrumbList>
				</Breadcrumb>

				<Suspense fallback={'Loading...'}>
					<CourseEditorStoreProvider initialStudents={[]}>
						{session.institution.institutionId && (
							<CourseEditor educationLevels={educationLevels} />
						)}
					</CourseEditorStoreProvider>
				</Suspense>
			</div>
		</div>
	);
}
