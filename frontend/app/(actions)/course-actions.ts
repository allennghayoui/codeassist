'use server';

import { getSessionCookie } from '@/lib/auth-utils';
import { UnauthorizedError } from '@/lib/exceptions';
import { CourseType } from '@/lib/types/entity-types';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { buildMetadataURI } from '@/lib/utils';
import { revalidatePath } from 'next/cache';
import { redirect } from 'next/navigation';

export async function saveCourse(formData: FormData, courseId?: number) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	let newCourse: CourseType;

	try {
		const url = courseId
			? `${process.env.NEXT_PUBLIC_API_URL}/courses/${courseId}`
			: `${process.env.NEXT_PUBLIC_API_URL}/courses`;

		const response = await fetch(url, {
			method: courseId ? 'PUT' : 'POST',
			cache: 'no-store',
			headers: {
				Cookie: `id=${sessionCookie.value}`,
				'Content-Type': 'application/json'
			},
			body: JSON.stringify({
				title: formData.get('title'),
				description: formData.get('description'),
				createdAt: formData.get('createdAt'),
				instructorEmail: formData.get('instructorEmail'),
				studentEmails: JSON.parse(
					formData.get('studentEmails') as string
				)
			})
		});

		if (response.status === 401) throw new UnauthorizedError();

		if (!response.ok) {
			const error = await response.json();
			throw new Error(error.detail);
		}

		newCourse = await response.json();
	} catch (error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}
	revalidatePath(`/courses`);

	if (courseId) {
		return { message: 'Saved successfully!' };
	}

	const courseURI = buildMetadataURI(newCourse.title, newCourse.courseId!);
	redirect(`/courses/${courseURI}`);
}

export async function deleteCourse(courseId: number) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie)
		throw new UnauthorizedError('Session expired please login again.');

	try {
		const response = await fetch(
			`${process.env.NEXT_PUBLIC_API_URL}/courses/${courseId}`,
			{
				cache: 'no-store',
				method: 'DELETE',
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
	redirect(`/courses`);
}
