import { getSessionCookie } from '@/lib/auth-utils';
import { UnauthorizedError } from '../exceptions';

/**
 * GET /simulators/ai_availability -> { available: boolean }.
 * Used by the instructor's simulator editor to gate the AI panel without
 * needing the encrypted institution AI key.
 */
export async function fetchSimulatorAIAvailability(): Promise<boolean> {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie) throw new UnauthorizedError();

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/simulators/ai_availability`,
		{
			headers: {
				Cookie: `id=${sessionCookie.value}`
			},
			cache: 'no-store'
		}
	);

	if (response.status === 401) throw new UnauthorizedError();

	if (!response.ok) return false;

	const body: { available: boolean } = await response.json();
	return Boolean(body.available);
}
