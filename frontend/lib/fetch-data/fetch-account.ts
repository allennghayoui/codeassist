'use server';

import { getSessionCookie } from '@/lib/auth-utils';
import { UnauthorizedError } from '../exceptions';
import { AccountType } from '../types/entity-types';

export async function fetchAccountById(
	accountId?: number
): Promise<AccountType> {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie) throw new UnauthorizedError();

	const url = `${process.env.NEXT_PUBLIC_API_URL}/accounts/by_id?targetAccountId=${accountId}`;

	const response = await fetch(url, {
		headers: {
			Cookie: `id=${sessionCookie.value}`
		},
		cache: 'no-store'
	});

	if (response.status === 401) throw new UnauthorizedError();

	if (!response.ok) {
		const error = await response.json();
		throw new Error(error.detail);
	}

	return response.json();
}

export async function fetchProfile(): Promise<AccountType> {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie) throw new UnauthorizedError();

	const url = `${process.env.NEXT_PUBLIC_API_URL}/auth/me`;

	const response = await fetch(url, {
		headers: {
			Cookie: `id=${sessionCookie.value}`
		},
		cache: 'no-store'
	});

	if (response.status === 401) throw new UnauthorizedError();

	if (!response.ok) {
		const error = await response.json();
		throw new Error(error.detail);
	}

	return response.json();
}

export async function fetchAccountByEmail(email: string) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie) throw new UnauthorizedError();

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/accounts/by_email?targetEmail=${email}`,
			{
				headers: {
					Cookie: `id=${sessionCookie.value}`
				},
				cache: 'no-store'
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

		return { error: error };
	}
}

export async function fetchAccountsByInstitution(
	page: number = 1,
	sortId: string = 'NAME',
	sortDir: string = 'DESC',
	name?: string,
	role?: string
): Promise<{ accounts: AccountType[]; pageNumbers: (number | null)[] }> {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie) throw new UnauthorizedError();

	const response = await fetch(
		`${process.env.NEXT_PUBLIC_API_URL}/accounts/all?page=${page}&sortId=${sortId}&sortDir=${sortDir}${name ? `&name=${name}` : ''}${role ? `&role=${role}` : ''}`,
		{
			cache: 'no-store',
			headers: {
				Cookie: `id=${sessionCookie.value}`
			}
		}
	);

	if (response.status === 401) throw new UnauthorizedError();

	if (!response.ok) {
		const error = await response.json();
		throw new Error(error.detail);
	}

	return response.json();
}
