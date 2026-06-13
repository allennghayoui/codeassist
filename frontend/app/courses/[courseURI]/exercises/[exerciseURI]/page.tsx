import { fetchChatbotConversation } from '@/lib/fetch-data/fetch-chatbot-conversation';
import { fetchTutorAvailability } from '@/lib/fetch-data/fetch-tutor-availability';
import {
	fetchCourseExercises,
	fetchExercise
} from '@/lib/fetch-data/fetch-exercise';
import { fetchExerciseSolutionByStudentAndExercise } from '@/lib/fetch-data/fetch-exercise-solution';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import {
	fetchSimulator,
	fetchSimulators
} from '@/lib/fetch-data/fetch-simulator';

import {
	EXERCISE_STATUS_ENUM,
	type ExerciseType
} from '@/lib/types/entity-types';
import {
	checkPermission,
	extractMetadataFromURI,
} from '@/lib/utils';
import { fetchDifficultyLevels } from '@/lib/fetch-data/fetch-difficulty-levels';

import ExerciseEditor from '@/components/exercise/editor/exercise-editor';
import { Suspense } from 'react';

import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import CourseContentNav from '@/components/course/course-content-nav';
import CourseContentNavItems from '@/components/course/course-content-nav-items';
import { fetchCourseLectures } from '@/lib/fetch-data/fetch-lecture';
import { ExerciseSolutionStoreProvider } from '@/components/providers/exercise-solution-provider';
import { ExerciseEditorStoreProvider } from '@/components/providers/exercise-editor-provider';
import ExerciseMetadata from '@/components/exercise/exercise-metadata';
import ExerciseWorkspace from '@/components/exercise/exercise-workspace';
import InstructorComments from '@/components/exercise-solution/instructor-comments';
import ChatbotConversationPanel from '@/components/chatbot-conversation-panel/chatbot-conversation-panel';

interface ExercisePageProps {
	params: {
		courseURI: string;
		exerciseURI: string;
	};
}

const ExercisePage = async ({ params }: ExercisePageProps) => {
	const session = await fetchSession();

	const { id: exerciseId, name: exerciseTitle } = extractMetadataFromURI(
		params.exerciseURI
	);

	const exercise: ExerciseType = await fetchExercise(exerciseId);

	const hasAuthorCoursePermission = checkPermission(
		'AUTHOR_COURSE',
		session.role.permissions
	);

	if (hasAuthorCoursePermission) {
		const { id: courseId, name: courseTitle } = extractMetadataFromURI(
			params.courseURI
		);

		const courseLectures = await fetchCourseLectures(courseId);
		const courseExercises = await fetchCourseExercises(courseId);

		let simulators = await fetchSimulators();

		simulators = [
			...simulators,
			{ name: 'No Simulator', appCode: undefined }
		];

		const difficultyLevels = await fetchDifficultyLevels();

		return (
			<div className="flex flex-col items-center gap-10 px-20 py-8">
				<h1 className="text-5xl font-bold text-foreground">
					Exercise Editor
				</h1>
				<div className="flex flex-col gap-8">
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
								<BreadcrumbPage>{exerciseTitle}</BreadcrumbPage>
							</BreadcrumbItem>
						</BreadcrumbList>
					</Breadcrumb>

					<Suspense fallback={'Loading...'}>
						<ExerciseEditorStoreProvider
							title={exercise.title}
							programmingLanguage={exercise.programmingLanguage}
							deadline={exercise.deadline}
							difficultyLevel={exercise.difficultyLevel}
							exercisePrerequisites={
								exercise.exercisePrerequisites
							}
							lecturePrerequisites={exercise.lecturePrerequisites}
							programmingConcepts={exercise.programmingConcepts}
							createdAt={exercise.createdAt}
							exerciseGiven={exercise.exerciseGiven}
							proposedSolution={exercise.proposedSolution}
							simulator={exercise.simulator}
							starterCode={exercise.starterCode}
							unitTests={exercise.unitTests}
						>
							<ExerciseEditor
								courseLectures={courseLectures}
								courseExercises={courseExercises}
								exercise={exercise}
								simulators={simulators}
								courseURI={params.courseURI}
								difficultyLevels={difficultyLevels}
							/>
						</ExerciseEditorStoreProvider>
					</Suspense>
				</div>
			</div>
		);
	}

	const { id: courseId } = extractMetadataFromURI(params.courseURI);

	const exercises = await fetchCourseExercises(courseId);

	const lectures = await fetchCourseLectures(courseId);

	const simulator = exercise.simulator
		? await fetchSimulator(exercise.simulator.simulatorId!)
		: null;

	const exerciseSolution = await fetchExerciseSolutionByStudentAndExercise(
		exercise.exerciseId!
	);

	const chatbotConversation = await fetchChatbotConversation(exerciseId);

	const tutorAvailable = await fetchTutorAvailability();

	const isExerciseSolutionReadOnly =
		exerciseSolution?.exerciseStatus === EXERCISE_STATUS_ENUM.GRADED ||
		exerciseSolution?.exerciseStatus === EXERCISE_STATUS_ENUM.SUBMITTED;

	return (
		<div className="h-full">
			<CourseContentNav>
				<CourseContentNavItems
					exercises={exercises}
					lectures={lectures}
				/>
			</CourseContentNav>
			<Suspense fallback="Loading...">
				<ExerciseSolutionStoreProvider
					initialModifiedSolutionCode={
						exerciseSolution?.exerciseSolutionContent
					}
				>
					<div className="flex h-full">
						<div className="flex size-full flex-col items-center overflow-y-auto py-8">
							<ExerciseMetadata
								exercise={exercise}
								exerciseSolution={exerciseSolution}
							/>

							<ExerciseWorkspace
								readOnly={isExerciseSolutionReadOnly}
								exercise={exercise}
								simulator={simulator}
								exerciseSolution={exerciseSolution}
							/>

							{exerciseSolution &&
								exerciseSolution.instructorComments && (
									<InstructorComments
										readOnly={true}
										className="min-h-20 bg-white p-4"
										initialInstructorComments={
											exerciseSolution.instructorComments
										}
									/>
								)}
						</div>

						<div className="flex w-full basis-1/3 flex-col">
							<ChatbotConversationPanel
								disabled={isExerciseSolutionReadOnly}
								tutorAvailable={tutorAvailable}
								exercise={exercise}
								chatbotConversation={chatbotConversation}
							/>
						</div>
					</div>
				</ExerciseSolutionStoreProvider>
			</Suspense>
		</div>
	);
};

export default ExercisePage;
