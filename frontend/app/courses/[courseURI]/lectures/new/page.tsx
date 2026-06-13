import LectureEditor from '@/components/lecture/lecture-editor';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { checkPermission, extractMetadataFromURI } from '@/lib/utils';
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

interface LectureNewPageProps {
	params: {
		lectureURI: string;
		courseURI: string;
	};
}

export default async function LectureNewPage({ params }: LectureNewPageProps) {
	const session = await fetchSession();

	const { id: courseId, name: courseTitle } = extractMetadataFromURI(
		params.courseURI
	);

	const hasCreateEditorPermission = checkPermission(
		'AUTHOR_COURSE',
		session.role.permissions
	);

	if (!hasCreateEditorPermission) redirect(`/courses/${courseId}`);

	return (
		<div className="flex flex-col items-center gap-10 pt-20">
			<h1 className="text-5xl font-bold text-foreground">Lecture Editor</h1>
			<div className="flex w-full flex-col items-start gap-8 px-80">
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
							<BreadcrumbPage>New Lecture</BreadcrumbPage>
						</BreadcrumbItem>
					</BreadcrumbList>
				</Breadcrumb>

				<Suspense fallback={'Loading...'}>
					<LectureEditor courseURI={params.courseURI} />
				</Suspense>
			</div>
		</div>
	);
}
