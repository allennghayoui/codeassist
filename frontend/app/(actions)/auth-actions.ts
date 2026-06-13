'use server';

import { redirect } from 'next/navigation';
import { cookies } from 'next/headers';
import { PasswordResetRequired, UnauthorizedError } from '@/lib/exceptions';
import { getSessionCookie } from '@/lib/auth-utils';

/**
 * FastAPI returns validation errors as { detail: [ { loc, msg, type, ... }, ... ] }.
 * Naive `new Error(error.detail)` then stringifies the list to "[object Object]".
 * Pull a readable message out (or fall back to JSON) so the toast is useful.
 */
function extractErrorMessage(body: unknown): string {
	if (!body || typeof body !== 'object') return String(body);
	const detail = (body as { detail?: unknown }).detail;
	if (typeof detail === 'string') return detail;
	if (Array.isArray(detail)) {
		return detail
			.map(d => {
				if (d && typeof d === 'object' && 'msg' in d) {
					return String((d as { msg: unknown }).msg);
				}
				return JSON.stringify(d);
			})
			.join('; ');
	}
	if (detail && typeof detail === 'object') return JSON.stringify(detail);
	return JSON.stringify(body);
}

/**
 * Decide which page to land on after a successful login, based on the user's
 * permissions. Course-perm users (instructors + students) land on /courses,
 * pure admins on /accounts, simulator-only on /simulators; otherwise the
 * always-visible /profile is the fallback.
 */
function pickPostLoginLanding(permissions: string[]): string {
	const perms = new Set(permissions);
	if (perms.has('AUTHOR_COURSE') || perms.has('TAKE_COURSE'))
		return '/courses';
	if (
		perms.has('MANAGE_USERS') ||
		perms.has('MANAGE_ROLES') ||
		perms.has('CONFIGURE_AI_TUTOR')
	)
		return '/accounts';
	if (perms.has('AUTHOR_SIMULATOR')) return '/simulators';
	return '/profile';
}

export async function login(formData: FormData) {
	let landing = '/courses';

	try {
		if (!formData.get('email') || !formData.get('password')) {
			throw new UnauthorizedError();
		}

		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/auth/login`,
			{
				cache: 'no-store',
				method: 'POST',
				body: JSON.stringify({
					email: formData.get('email'),
					password: formData.get('password')
				}),
				headers: {
					'Content-Type': 'application/json'
				}
			}
		);

		if (response.status === 401 || response.status === 403) {
			const error = await response.json();
			throw new UnauthorizedError(extractErrorMessage(error));
		}

		if (!response.ok) {
			const error = await response.json();
			throw new Error(extractErrorMessage(error));
		}

		// Extract session cookie
		const cookieString = response.headers.getSetCookie()[0].split(';')[0];

		const cookieObject = {
			key: cookieString.split('=')[0],
			value: cookieString.split('=')[1]
		};

		// Set Cookie on the client
		cookies().set(cookieObject.key, cookieObject.value, {
			secure: true,
			httpOnly: true,
			sameSite: 'lax'
		});

		const responseBody: {
			passwordResetRequired: boolean;
			permissions?: string[];
		} = await response.json();

		if (responseBody.passwordResetRequired) {
			throw new PasswordResetRequired('Password reset required');
		}

		landing = pickPostLoginLanding(responseBody.permissions ?? []);
	} catch (error) {
		if (error instanceof PasswordResetRequired) redirect('/reset-password');

		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}

	redirect(landing);
}

export async function logout() {
	try {
		const sessionCookie = getSessionCookie();

		if (!sessionCookie) redirect('/login');

		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/auth/logout`,
			{
				cache: 'no-store',
				method: 'POST',
				headers: {
					'Content-Type': 'application/json',
					Cookie: `id=${sessionCookie?.value}`
				}
			}
		);

		if (response.status === 401) {
			throw Error('Invalid session');
		}

		if (!response.ok) {
			const error = await response.json();
			throw new Error(extractErrorMessage(error));
		}

		cookies().set('id', '', { maxAge: 0 });
	} catch (error) {
		console.error(error);
		throw error;
	}

	redirect('/login');
}

export async function resetPassword(formData: FormData) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/auth/reset_password`,
			{
				method: 'PUT',
				cache: 'no-store',
				headers: {
					Cookie: `id=${sessionCookie?.value}`,
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					oldPassword: formData.get('currentPassword'),
					newPassword: formData.get('newPassword')
				})
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

		if (!response.ok) {
			const error = await response.json();
			throw new Error(extractErrorMessage(error));
		}
	} catch (error) {
		if (error instanceof Error && error.name === UnauthorizedError.name) {
			return { error: 'Invalid credentials' };
		} else if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}

	await logout();
}

export async function resetForgottenPassword(
	formData: FormData,
	token: string
) {
	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/auth/reset_forgotten_password?token=${token}`,
			{
				method: 'PUT',
				cache: 'no-store',
				headers: {
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					newPassword: formData.get('newPassword')
				})
			}
		);

		if (response.status === 401) throw new UnauthorizedError();

		if (!response.ok) {
			const error = await response.json();
			throw new Error(extractErrorMessage(error));
		}
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}

	redirect('/login');
}

export async function forgotPasswordRequest(formData: FormData) {
	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/auth/forgot_password`,
			{
				method: 'POST',
				cache: 'no-store',
				headers: {
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					email: formData.get('email')
				})
			}
		);

		if (!response.ok) {
			const error = await response.json();
			throw new Error(extractErrorMessage(error));
		}
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}
}
