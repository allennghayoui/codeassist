'use client';

import Link from 'next/link';

import ExerciseCard from './exercise-card';

import type { CourseType, ExerciseType } from '@/lib/types/entity-types';
import { buildMetadataURI, checkPermission } from '@/lib/utils';
import { useSessionStore } from '../providers/session-provider';
import { redirect } from 'next/navigation';
import {
	Dialog,
	DialogContent,
	DialogDescription,
	DialogHeader,
	DialogTitle,
	DialogTrigger
} from '../ui/dialog';

interface ExercisesGridProps {
	exercises: ExerciseType[];
	course: CourseType;
}

const ExercisesGrid = ({ exercises, course }: ExercisesGridProps) => {
	const { session } = useSessionStore(state => state);

	if (!session) redirect('/login');

	const hasCreateExercisePermission = checkPermission(
		'AUTHOR_COURSE',
		session?.role.permissions
	);

	const hasUpdateExercisePermission = checkPermission(
		'AUTHOR_COURSE',
		session?.role.permissions
	);

	const courseURI = buildMetadataURI(course.title, course.courseId!);

	const isInstructor = session.accountId === course.instructor.accountId;

	const hasEditorPermission =
		(hasCreateExercisePermission && isInstructor) ||
		(hasUpdateExercisePermission && isInstructor);

	return (
		<div className="flex h-full flex-col items-center gap-10 pb-10">
			<div className="grid h-full grid-cols-3 gap-x-40 gap-y-10">
				{exercises.map(exercise => {
					const exerciseURI = buildMetadataURI(
						exercise.title!,
						exercise.exerciseId!
					);

					const exerciseSolution = exercise.exerciseSolutions?.find(
						exerciseSolution =>
							exerciseSolution.studentId === session.accountId
					);

					const hasPrerequisites =
						exercise.exercisePrerequisites.length > 0 ||
						exercise.lecturePrerequisites.length > 0;

					if (hasEditorPermission) {
						return (
							<div
								className="min-w-80 bg-white px-6 py-4"
								key={exercise.exerciseId}
							>
								{session && (
									<ExerciseCard
										course={course}
										session={session}
										exercise={exercise}
										exerciseSolution={exerciseSolution}
									/>
								)}
							</div>
						);
					}

					return (
						<div
							key={exercise.exerciseId}
							className="flex min-w-80 flex-col items-start gap-2 bg-white px-6 py-4 hover:drop-shadow-lg"
						>
							<Link
								className="w-full"
								href={`/courses/${courseURI}/exercises/${exerciseURI}`}
							>
								<ExerciseCard
									course={course}
									session={session}
									exercise={exercise}
									exerciseSolution={exerciseSolution}
								/>
							</Link>

							{hasPrerequisites && (
								<Dialog>
									<DialogTrigger className="hover:underline hover:underline-offset-2">
										Pre-requisites
									</DialogTrigger>
									<DialogContent className="w-fit">
										<DialogHeader>
											<DialogTitle>
												Pre-requisites
											</DialogTitle>
											<DialogDescription>
												This is a list of pre-requisites
												that should be completed before
												solving this exercise
											</DialogDescription>
										</DialogHeader>

										{!(
											exercise.lecturePrerequisites ||
											exercise.exercisePrerequisites
										) && (
											<div className="flex flex-col items-center p-10">
												<h2 className="font-semibold">
													No Pre-requisites
												</h2>
											</div>
										)}

										{exercise.lecturePrerequisites.length >
											0 && (
											<div className="flex flex-col items-start">
												<h2 className="font-semibold">
													Lecture Pre-requisites
												</h2>
												<div>
													{exercise.lecturePrerequisites?.map(
														lecture => (
															<Link
																key={
																	lecture.lectureId
																}
																href={`lectures/${buildMetadataURI(lecture.name, lecture.lectureId!)}`}
															>
																{lecture.name}
															</Link>
														)
													)}
												</div>
											</div>
										)}

										{exercise.exercisePrerequisites.length >
											0 && (
											<div className="flex flex-col items-start">
												<h2 className="font-semibold">
													Exercise Pre-requisites
												</h2>

												<div>
													{exercise.exercisePrerequisites?.map(
														exercise => (
															<Link
																key={
																	exercise.exerciseId
																}
																href={`exercise/${buildMetadataURI(exercise.title!, exercise.exerciseId!)}`}
															>
																{exercise.title}
															</Link>
														)
													)}
												</div>
											</div>
										)}
									</DialogContent>
								</Dialog>
							)}
						</div>
					);
				})}
			</div>

			{exercises.length === 0 && (
				<div>
					<p>No exercises available.</p>
				</div>
			)}

			{hasEditorPermission && (
				<Link
					href={`/courses/${buildMetadataURI(course.title, course.courseId!)}/exercises/new`}
					className="bg-primary px-4 py-2 text-xl font-bold text-white drop-shadow-lg duration-300 hover:bg-primary/90"
				>
					+ New Exercise
				</Link>
			)}
		</div>
	);
};

export default ExercisesGrid;
