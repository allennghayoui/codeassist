'use server';

import { getSessionCookie } from '@/lib/auth-utils';
import { UnauthorizedError } from '@/lib/exceptions';
import { extractMetadataFromURI } from '@/lib/utils';
import { revalidatePath } from 'next/cache';
import { redirect } from 'next/navigation';

export async function runExerciseSolutionCode(
	formData: FormData,
	exerciseId: number
) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/exercise_solutions/run/${exerciseId}`,
			{
				method: 'POST',
				cache: 'no-store',
				headers: {
					Cookie: `id=${sessionCookie.value}`,
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					exerciseSolutionContent: formData.get('solutionCode')
				})
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

		if (!response.ok) {
			const error = await response.json();
			throw new Error(error.detail);
		}

		return response.json();
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}
}

export async function submitExerciseSolution(formData: FormData) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	const courseURI = formData.get('courseURI') as string;
	const exerciseURI = formData.get('exerciseURI') as string;

	const { id: exerciseId } = extractMetadataFromURI(exerciseURI);

	try {
		// Backend: POST /exercise_solutions?targetExerciseId=  (was wrongly PUT
		// /exercise_solutions/submit?target_exercise_id= — broken method + path + casing).
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/exercise_solutions?targetExerciseId=${exerciseId}`,
			{
				method: 'POST',
				cache: 'no-store',
				headers: {
					Cookie: `id=${sessionCookie.value}`,
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					exerciseSolutionContent: formData.get('solutionCode')
				})
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

		if (!response.ok) {
			const error = await response.json();
			throw new Error(error.detail);
		}

		revalidatePath(`courses/${courseURI}`);
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}
}

export async function gradeExerciseSolution(
	formData: FormData,
	exerciseSolutionId: number,
	exerciseId: number
) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	const courseURI = formData.get('courseURI');
	const exerciseURI = formData.get('exerciseURI');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/exercise_solutions/${exerciseSolutionId}?targetExerciseId=${exerciseId}`,
			{
				method: 'PUT',
				cache: 'no-store',
				headers: {
					Cookie: `id=${sessionCookie.value}`,
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					currentGrade: formData.get('currentGrade'),
					instructorComments: formData.get('instructorComments')
				})
			}
		);

		if (response.status === 401) {
			const error = await response.json();
			throw new UnauthorizedError(error.detail);
		}

		if (!response.ok) {
			const error = await response.json();
			throw new Error(error.detail);
		}

		revalidatePath(`/`);
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}

	redirect(`/courses/${courseURI}/exercises/${exerciseURI}/solutions?page=1`);
}
