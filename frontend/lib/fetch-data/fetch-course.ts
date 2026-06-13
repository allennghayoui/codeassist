import { UnauthorizedError } from '../exceptions';
import type { CourseType } from '../types/entity-types';
import { getSessionCookie } from '@/lib/auth-utils';

export async function fetchCourse(courseId: number): Promise<CourseType> {
	const sessionCookie = getSessionCookie();

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/courses/${courseId}`,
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

export async function fetchAccountCourses() {
	const sessionCookie = getSessionCookie();

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/courses/account_courses`,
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

export async function fetchInstitutionCourses(
	page: number = 1,
	sortId: string = 'TITLE',
	sortDir: string = 'DESC',
	title?: string,
	instructor?: string
) {
	const sessionCookie = getSessionCookie();

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/courses/all/?page=${page}&sortId=${sortId}&sortDir=${sortDir}${title ? `&title=${title}` : ''}${instructor ? `&instructor=${instructor}` : ''}`,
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
