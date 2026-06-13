'use server';

import { revalidatePath } from 'next/cache';
import { getSessionCookie } from '@/lib/auth-utils';
import { UnauthorizedError } from '@/lib/exceptions';
import type { AccountType } from '@/lib/types/entity-types';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { redirect } from 'next/navigation';

export async function saveAccount(formData: FormData, accountId?: number) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	const session = await fetchSession();

	const password = formData.get('temporaryPassword');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/accounts${accountId ? `/${accountId}` : ''}`,
			{
				method: accountId ? 'PUT' : 'POST',
				cache: 'no-store',
				headers: {
					Cookie: `id=${sessionCookie.value}`,
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					firstName: formData.get('firstName'),
					lastName: formData.get('lastName'),
					dateOfBirth: formData.get('dateOfBirth'),
					email: formData.get('email'),
					createdAt: new Date().toISOString(),
					institution: {
						institutionId: session.institution.institutionId,
						name: session.institution.name
					},
					educationLevel: {
						name: formData.get('educationLevelName')
					},
					role: { name: formData.get('roleName') },
					...(password ? { password } : {})
				})
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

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

	revalidatePath('/accounts');

	if (accountId) {
		return { message: 'Account information saved' };
	}

	redirect('/accounts');
}

// FUTURE PROFILE UPLOAD FEATURE
export async function saveProfile(
	formData: FormData,
	profileInformation: AccountType
) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/accounts/${profileInformation.accountId}`,
			{
				method: 'PUT',
				cache: 'no-store',
				headers: {
					Cookie: `id=${sessionCookie?.value}`,
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					firstName: formData.get('firstName'),
					lastName: formData.get('lastName'),
					dateOfBirth: formData.get('dateOfBirth'),
					email: profileInformation.email,
					createdAt:
						profileInformation.createdAt ??
						new Date().toISOString(),
					institution: {
						institutionId:
							profileInformation.institution.institutionId,
						name: profileInformation.institution.name
					},
					educationLevel: {
						educationLevelId:
							profileInformation.educationLevel.educationLevelId,
						name: profileInformation.educationLevel.name
					},
					role: {
						roleId: profileInformation.role.roleId,
						name: profileInformation.role.name
					},
					profilePictureUri: formData.get('profilePictureUri')
				})
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

		if (!response.ok) {
			const error = await response.json();
			throw new Error(error.detail);
		}

		revalidatePath('/');

		return { message: 'Account information Saved' };
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}
}

export async function getAccountBatch(formData: FormData) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/accounts/get_batch`,
			{
				method: 'POST',
				cache: 'no-store',
				body: formData,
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
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}
}

export async function addAccountBatch(formData: FormData) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/accounts/add_batch`,
			{
				method: 'POST',
				cache: 'no-store',
				body: formData,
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
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}

	revalidatePath('/accounts');
	redirect('/accounts');
}

export async function deleteAccount(accountId: number) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/accounts/${accountId}`,
			{
				method: 'DELETE',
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
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}

	revalidatePath('/accounts');

	return { message: 'Account successfully deleted' };
}
