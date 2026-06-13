import { redirect } from 'next/navigation';
import { getSessionCookie } from '../auth-utils';
import { UnauthorizedError } from '../exceptions';

// GET /chatbot_conversations/availability — whether the AI tutor is configured
// for the calling student's institution. Returns a single boolean (no provider/
// model/key) so the hint UI can disable itself proactively when unconfigured.
export async function fetchTutorAvailability(): Promise<boolean> {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie) redirect('/login');

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/chatbot_conversations/availability`,
		{
			cache: 'no-store',
			headers: {
				Cookie: `id=${sessionCookie.value}`
			}
		}
	);

	if (response.status === 401) throw new UnauthorizedError;

	if (!response.ok) {
		const error = await response.json();
		throw new Error(error.detail);
	}

	const data: { available: boolean } = await response.json();

	return data.available;
}
