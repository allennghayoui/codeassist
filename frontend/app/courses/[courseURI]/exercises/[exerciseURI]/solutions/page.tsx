import { columns } from '@/components/exercise-solution/exercise-solution-columns';
import ExerciseSolutionDataTable from '@/components/exercise-solution/exercise-solution-data-table';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import { fetchExercise } from '@/lib/fetch-data/fetch-exercise';
import { fetchExerciseFeedbackSummary } from '@/lib/fetch-data/fetch-exercise-feedback';
import { fetchExerciseSolutions } from '@/lib/fetch-data/fetch-exercise-solution';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { ExerciseSolutionType } from '@/lib/types/entity-types';
import { extractMetadataFromURI } from '@/lib/utils';
import { redirect, RedirectType } from 'next/navigation';
import { Suspense } from 'react';

interface SolutionsListPageProps {
	params: {
		courseURI: string;
		exerciseURI: string;
	};
	searchParams: {
		page: number;
		sortId?: string;
		sortDir?: string;
		exerciseStatusName?: string;
	};
}

export default async function SolutionsListPage({
	params,
	searchParams
}: SolutionsListPageProps) {
	const session = await fetchSession();

	const { page, sortId, sortDir, exerciseStatusName } = searchParams;

	if (!page || !sortId || !sortDir) {
		redirect(
			`?page=1&sortId=SUBMITTED_ON&sortDir=DESC${exerciseStatusName ? `&exerciseStatusName=${exerciseStatusName}` : ''}`,
			RedirectType.replace
		);
	}

	const { name: courseTitle } = extractMetadataFromURI(params.courseURI);
	const { id: exerciseId, name: exerciseTitle } = extractMetadataFromURI(
		params.exerciseURI
	);

	const exercise = await fetchExercise(exerciseId);

	const {
		exerciseSolutions,
		pageNumbers
	}: {
		exerciseSolutions: ExerciseSolutionType[];
		pageNumbers: (number | null)[];
	} = await fetchExerciseSolutions(
		exerciseId,
		page,
		sortId,
		sortDir,
		exerciseStatusName
	);

	const exerciseFeedbackSummary =
		await fetchExerciseFeedbackSummary(exerciseId);

	return (
		<div className="flex flex-col items-center gap-10 py-4">
			<h1 className="text-5xl font-bold text-foreground">
				Exercise Solutions
			</h1>
			<div className="flex w-full flex-col items-start gap-8 px-40">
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

						<BreadcrumbItem>{exerciseTitle}</BreadcrumbItem>

						<BreadcrumbSeparator />

						<BreadcrumbItem>
							<BreadcrumbPage>Solutions</BreadcrumbPage>
						</BreadcrumbItem>
					</BreadcrumbList>
				</Breadcrumb>

				<Suspense fallback="Loading...">
					<ExerciseSolutionDataTable
						columns={columns}
						data={exerciseSolutions.map(solution => ({
							...solution,
							exercise
						}))}
						pageNumbers={pageNumbers}
						exerciseFeedbackSummary={exerciseFeedbackSummary}
					/>
				</Suspense>
			</div>
		</div>
	);
}
