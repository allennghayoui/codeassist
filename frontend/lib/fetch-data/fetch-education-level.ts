import { getSessionCookie } from '../auth-utils';
import { UnauthorizedError } from '../exceptions';
import { EducationLevelType } from '../types/entity-types';

export async function fetchEducationLevels(): Promise<EducationLevelType[]> {
	const sessionCookie = getSessionCookie();

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/education_levels/all`,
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
