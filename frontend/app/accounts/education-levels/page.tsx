import { fetchSession } from '@/lib/fetch-data/fetch-session';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import { Suspense } from 'react';
import EducationLevelDataTable from '@/components/education-level/education-level-table';
import { fetchEducationLevels } from '@/lib/fetch-data/fetch-education-level';

export default async function EducationLevelsPage() {
	const session = await fetchSession();

	const educationLevels = await fetchEducationLevels();

	return (
		<div className="flex flex-col items-center gap-10 px-20 py-8">
			<h1 className="text-5xl font-bold text-foreground">
				Education Levels
			</h1>
			<div className="flex w-[40rem] flex-col gap-8">
				<Breadcrumb className="flex w-full items-start">
					<BreadcrumbList className="text-lg text-foreground">
						<BreadcrumbItem>
							<BreadcrumbLink href="/accounts">
								Accounts
							</BreadcrumbLink>
						</BreadcrumbItem>

						<BreadcrumbSeparator />

						<BreadcrumbItem>
							<BreadcrumbPage>Education Levels</BreadcrumbPage>
						</BreadcrumbItem>
					</BreadcrumbList>
				</Breadcrumb>

				<Suspense fallback={'Loading...'}>
					<EducationLevelDataTable
						educationLevels={educationLevels}
					/>
				</Suspense>
			</div>
		</div>
	);
}
