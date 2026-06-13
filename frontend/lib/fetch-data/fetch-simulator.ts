import { getSessionCookie } from '@/lib/auth-utils';
import { SimulatorType } from '../types/entity-types';
import { redirect } from 'next/navigation';
import { UnauthorizedError } from '../exceptions';

export async function fetchSimulator(
	simulatorId: number
): Promise<SimulatorType | null> {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie) redirect('/login');

	if (!simulatorId) return null;

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/simulators/${simulatorId}`,
		{
			headers: {
				Cookie: `id=${sessionCookie?.value}`
			},
			cache: 'no-store'
		}
	);

	if (response.status === 401) throw new UnauthorizedError();

	if (response.status === 404) {
		return null;
	}

	return response.json();
}

export async function fetchSimulators(): Promise<SimulatorType[]> {
	const sessionCookie = getSessionCookie();

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/simulators/all/`,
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
