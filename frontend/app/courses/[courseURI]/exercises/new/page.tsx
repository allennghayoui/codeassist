import ExerciseEditor from '@/components/exercise/editor/exercise-editor';
import { fetchDifficultyLevels } from '@/lib/fetch-data/fetch-difficulty-levels';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { fetchSimulators } from '@/lib/fetch-data/fetch-simulator';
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
import { ExerciseEditorStoreProvider } from '@/components/providers/exercise-editor-provider';
import { fetchCourseLectures } from '@/lib/fetch-data/fetch-lecture';
import { fetchCourseExercises } from '@/lib/fetch-data/fetch-exercise';

interface ExerciseNewPageProps {
	params: {
		exerciseId: number;
		courseURI: string;
	};
}

export default async function ExerciseNewPage({
	params
}: ExerciseNewPageProps) {
	const session = await fetchSession();

	const hasCreateEditorPermission = checkPermission(
		'AUTHOR_COURSE',
		session.role.permissions
	);

	const { id: courseId, name: courseTitle } = extractMetadataFromURI(
		params.courseURI
	);

	if (!hasCreateEditorPermission) redirect(`/courses/${courseId}`);

	const difficultyLevels = await fetchDifficultyLevels();

	const courseLectures = await fetchCourseLectures(courseId);
	const courseExercises = await fetchCourseExercises(courseId);

	let simulators = await fetchSimulators();

	simulators = [...simulators, { name: 'No Simulator', appCode: undefined }];

	const initialStarterCode = `class Solution:
	pass
	`;

	const initialUnitTests = `import unittest

class TestSolution(unittest.TestCase):
    def test_solution(self):
        solution = Solution()


if __name__ == "__main__":
    loaded_test = unittest.TestLoader().loadTestsFromTestCase(TestSolution)
    
    result = unittest.TextTestRunner().run(loaded_test)`;

	return (
		<div className="flex flex-col items-center gap-10 py-8">
			<h1 className="text-5xl font-bold text-foreground">
				Exercise Editor
			</h1>
			<div className="flex flex-col items-start gap-8">
				<div className="flex w-full items-start">
					<Breadcrumb>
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
								<BreadcrumbPage>New Exercise</BreadcrumbPage>
							</BreadcrumbItem>
						</BreadcrumbList>
					</Breadcrumb>
				</div>
				<Suspense fallback={'Loading...'}>
					<ExerciseEditorStoreProvider
						programmingConcepts={[]}
						difficultyLevel={{
							difficultyLevelId: 1,
							name: 'EASY'
						}}
						unitTests={initialUnitTests}
						starterCode={{ code: initialStarterCode }}
						lecturePrerequisites={[]}
						exercisePrerequisites={[]}
					>
						<ExerciseEditor
							simulators={simulators}
							courseURI={params.courseURI}
							difficultyLevels={difficultyLevels}
							courseLectures={courseLectures}
							courseExercises={courseExercises}
						/>
					</ExerciseEditorStoreProvider>
				</Suspense>
			</div>
		</div>
	);
}
