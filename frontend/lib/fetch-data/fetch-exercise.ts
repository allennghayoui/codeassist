import { UnauthorizedError } from '../exceptions';
import { ExerciseType } from '../types/entity-types';
import { getSessionCookie } from '@/lib/auth-utils';

export async function fetchExercise(exerciseId: number) {
	const sessionCookie = getSessionCookie();

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/exercises/${exerciseId}`,
		{
			headers: {
				Cookie: `id=${sessionCookie?.value}`
			},
			cache: 'no-store'
		}
	);

	if (response.status === 401) throw new UnauthorizedError();

	return response.json();
}

export async function fetchCourseExercises(
	targetCourseId: number
): Promise<ExerciseType[]> {
	const sessionCookie = getSessionCookie();

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/exercises/all/?targetCourseId=${targetCourseId}`,
		{
			headers: {
				Cookie: `id=${sessionCookie?.value}`
			},
			cache: 'no-store'
		}
	);

	if (response.status === 401) throw new UnauthorizedError();

	return response.json();
}
