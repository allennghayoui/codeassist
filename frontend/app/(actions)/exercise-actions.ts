'use server';

import { getSessionCookie } from '@/lib/auth-utils';
import { UnauthorizedError } from '@/lib/exceptions';
import { ExerciseType } from '@/lib/types/entity-types';
import { buildMetadataURI, extractMetadataFromURI } from '@/lib/utils';
import { revalidatePath } from 'next/cache';
import { redirect } from 'next/navigation';

export async function saveExercise(
	formData: FormData,
	courseURI: string,
	exerciseId?: number
) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	let newExercise: ExerciseType;

	const { id: targetCourseId } = extractMetadataFromURI(courseURI);

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/exercises/${exerciseId ? `${exerciseId}` : ''}?targetCourseId=${targetCourseId}`,
			{
				method: exerciseId ? 'PUT' : 'POST',
				headers: {
					Cookie: `id=${sessionCookie?.value}`,
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					title: formData.get('title'),
					programmingLanguage: formData.get('programmingLanguage'),
					exerciseGiven: formData.get('exerciseGiven'),
					unitTests: formData.get('unitTests'),
					proposedSolution: formData.get('proposedSolution') ?? '',
					maxGrade: formData.get('maxGrade'),
					deadline: formData.get('deadline'),
					difficultyLevelId: formData.get('difficultyLevelId'),
					programmingConcepts: JSON.parse(
						formData.get('programmingConcepts') as string
					),
					simulatorId: JSON.parse(
						formData.get('simulatorId') as string
					),
					starterCode: JSON.parse(
						formData.get('starterCode') as string
					),
					lecturePrerequisitesIds: JSON.parse(
						formData.get('lecturePrerequisitesIds') as string
					),
					exercisePrerequisitesIds: JSON.parse(
						formData.get('exercisePrerequisitesIds') as string
					)
				})
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

		if (!response.ok) {
			const error = await response.json();
			throw new Error(error.detail);
		}

		newExercise = await response.json();
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}

	revalidatePath(`/`);

	if (exerciseId) {
		return { message: 'Saved successfully!' };
	}

	const exerciseURI = buildMetadataURI(
		newExercise.title!,
		newExercise.exerciseId!
	);

	redirect(`/courses/${courseURI}/exercises/${exerciseURI}`);
}

export async function deleteExercise(exerciseId: number, courseURI: string) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/exercises/${exerciseId}`,
			{
				method: 'DELETE',
				cache: 'no-store',
				headers: {
					Cookie: `id=${sessionCookie.value}`,
					'Content-Type': 'application/json'
				}
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

		if (!response.ok) {
			const error = await response.json();
			throw new Error(error.detail);
		}
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}

	revalidatePath(`/courses`);

	redirect(`/courses/${courseURI}`);
}
