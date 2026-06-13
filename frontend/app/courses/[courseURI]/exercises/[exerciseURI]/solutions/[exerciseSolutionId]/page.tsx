import ExerciseSolutionGrading from '@/components/exercise-solution/exercise-solution-grading';
import { fetchExercise } from '@/lib/fetch-data/fetch-exercise';
import { fetchExerciseSolutionById } from '@/lib/fetch-data/fetch-exercise-solution';
import { fetchSimulator } from '@/lib/fetch-data/fetch-simulator';
import { ExerciseType } from '@/lib/types/entity-types';
import { extractMetadataFromURI } from '@/lib/utils';
import { Suspense } from 'react';

import {
	Breadcrumb,
	BreadcrumbEllipsis,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { ExerciseSolutionStoreProvider } from '@/components/providers/exercise-solution-provider';

interface SolutionPageProps {
	params: {
		courseURI: string;
		exerciseURI: string;
		exerciseSolutionId: number;
	};
}

export default async function SolutionPage({ params }: SolutionPageProps) {
	const session = await fetchSession();

	const { name: courseTitle } = extractMetadataFromURI(params.courseURI);
	const { id: exerciseId } = extractMetadataFromURI(params.exerciseURI);

	const exerciseSolution = await fetchExerciseSolutionById(
		params.exerciseSolutionId
	);

	const exercise: ExerciseType = await fetchExercise(exerciseId);
	const simulator = await fetchSimulator(exercise.simulator?.simulatorId!);

	if (!exerciseSolution) {
		return (
			<div className="flex flex-col items-center py-20">
				<h1 className="text-4xl font-semibold text-foreground">
					Not Found: Exercise Solution Not Found
				</h1>
			</div>
		);
	}
	return (
		<div className="flex flex-col items-center gap-4 py-4">
			<h1 className="text-5xl font-bold text-foreground">
				Exercise Solution Correction
			</h1>
			<div className="relative flex flex-col items-start gap-20 py-10 pl-10">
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

						<BreadcrumbEllipsis />

						<BreadcrumbSeparator />

						<BreadcrumbItem>
							<BreadcrumbLink href={`.`}>
								Solutions
							</BreadcrumbLink>
						</BreadcrumbItem>

						<BreadcrumbSeparator />

						<BreadcrumbItem>
							<BreadcrumbPage>
								{exerciseSolution.studentName}
							</BreadcrumbPage>
						</BreadcrumbItem>
					</BreadcrumbList>
				</Breadcrumb>

				<Suspense fallback="Loading...">
					<ExerciseSolutionStoreProvider
						initialModifiedSolutionCode={
							exerciseSolution.exerciseSolutionContent
						}
					>
						<ExerciseSolutionGrading
							exerciseSolution={exerciseSolution}
							exercise={exercise}
							simulator={simulator}
						/>
					</ExerciseSolutionStoreProvider>
				</Suspense>
			</div>
		</div>
	);
}
