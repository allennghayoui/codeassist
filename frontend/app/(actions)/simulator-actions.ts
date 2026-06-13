'use server';

import { getSessionCookie } from '@/lib/auth-utils';
import { UnauthorizedError } from '@/lib/exceptions';
import { SimulatorType } from '@/lib/types/entity-types';
import { revalidatePath } from 'next/cache';
import { redirect } from 'next/navigation';

export async function saveSimulator(formData: FormData, simulatorId?: number) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	let newSimulator: SimulatorType;

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/simulators${simulatorId ? `/${simulatorId}` : ''}`,
			{
				method: simulatorId ? 'PUT' : 'POST',
				cache: 'no-store',
				headers: {
					Cookie: `id=${sessionCookie.value}`,
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					name: formData.get('simulatorName'),
					appCode: formData.get('appCode')
						? formData.get('appCode')
						: ''
				})
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

		if (!response.ok) {
			const error = await response.json();
			throw new Error(error.detail);
		}

		newSimulator = await response.json();
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}
	revalidatePath(`/`);

	// if an old simulator is being updated do not redirect
	if (simulatorId) {
		return { message: 'Successfully saved!' };
	}

	// if a new simulator is created redirect to its new route
	redirect(`/simulators/${newSimulator.simulatorId}`);
}

export async function deleteSimulator(simulatorId?: number) {
	if (!simulatorId) throw new Error('Simulator not found');

	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/simulators/${simulatorId}`,
			{
				cache: 'no-store',
				method: 'DELETE',
				headers: {
					Cookie: `id=${sessionCookie.value}`
				}
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

		if (response.status === 400) {
			const error = await response.json();
			throw new Error(error.detail);
		}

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
	redirect(`/simulators`);
}

export interface SimulatorAuthorTurn {
	role: 'user' | 'assistant';
	content: string;
}

export interface SimulatorAuthorReply {
	message: string;
	updatedCode: string | null;
}

export async function askSimulatorAI(
	currentCode: string,
	instructorMessage: string,
	history: SimulatorAuthorTurn[]
): Promise<SimulatorAuthorReply | { error: string }> {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/simulators/generate_code`,
			{
				method: 'POST',
				cache: 'no-store',
				headers: {
					Cookie: `id=${sessionCookie.value}`,
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					currentCode,
					instructorMessage,
					history
				})
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

		if (!response.ok) {
			const error = await response.json();
			throw new Error(error.detail);
		}

		const body: { message: string; updatedCode: string | null } =
			await response.json();
		return { message: body.message, updatedCode: body.updatedCode ?? null };
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}
		return { error: String(error) };
	}
}
