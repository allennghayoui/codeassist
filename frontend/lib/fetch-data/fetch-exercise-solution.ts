import { getSessionCookie } from "@/lib/auth-utils";
import { ExerciseSolutionType } from "../types/entity-types";
import { UnauthorizedError } from "../exceptions";
import { redirect } from "next/navigation";


export async function fetchExerciseSolutionByStudentAndExercise(targetExerciseId: number): Promise<ExerciseSolutionType | null> {
	const sessionCookie =  getSessionCookie();

	if (!sessionCookie) redirect('/login');

	const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/exercise_solutions/?targetExerciseId=${targetExerciseId}`,
	{
		cache: 'no-store',
		headers: {
			Cookie: `id=${sessionCookie.value}`
		}
	});

	if (response.status === 401) throw new UnauthorizedError;

    if (response.status === 404) {
        return null
    }

	if (!response.ok) {
		const error = await response.json();
		throw new Error(error.detail)
	}

	return response.json();
}

export async function fetchExerciseSolutionById(exerciseSolutionId: number): Promise<ExerciseSolutionType> {
	const sessionCookie =  getSessionCookie();

	if (!sessionCookie) redirect('/login');

	const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/exercise_solutions/${exerciseSolutionId}`,
	{
		cache: 'no-store',
		headers: {
			Cookie: `id=${sessionCookie.value}`
		}
	});

	if (response.status === 401) throw new UnauthorizedError;

	if (!response.ok) {
		const error = await response.json();
		throw new Error(error.detail)
	}

	return response.json();
}


export async function fetchExerciseSolutions(
	exerciseId: number,
	page: number = 1,
	sortId: string = "SUBMITTED_ON",
	sortDir: string = "DESC",
	exerciseStatusName?: string
):
	Promise<{exerciseSolutions: ExerciseSolutionType[], pageNumbers: (number | null)[]}> {
	const sessionCookie =  getSessionCookie();

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/exercise_solutions/all/?targetExerciseId=${exerciseId}&page=${page}&sortId=${sortId}&sortDir=${sortDir}${exerciseStatusName ? `&exerciseStatusName=${exerciseStatusName}` : ''}`,
	{
		headers: {
			Cookie: `id=${sessionCookie?.value}`
		},
		cache: 'no-store'
	});

	if (response.status === 401) throw new UnauthorizedError;

	return response.json();
}
