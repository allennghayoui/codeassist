'use server';

import { getSessionCookie } from "@/lib/auth-utils";
import { UnauthorizedError } from "@/lib/exceptions";
import { revalidatePath } from "next/cache";

// PUT /institution_ai_config — set the institution's AI-tutor provider/model/key.
// The key is validated by a live test call on the backend, encrypted at rest,
// and never returned. A 400 means the provider rejected the credentials.
export async function saveInstitutionAIConfig(formData: FormData) {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie) throw new UnauthorizedError("Session expired please login again.");

	try {
		const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/institution_ai_config`, {
			method: 'PUT',
			cache: 'no-store',
			headers: {
				Cookie: `id=${sessionCookie.value}`,
				'Content-Type': 'application/json'
			},
			body: JSON.stringify({
				provider: formData.get('provider'),
				model: formData.get('model'),
				apiKey: formData.get('apiKey')
			})
		});

		if (response.status === 401) throw new UnauthorizedError;

		if (!response.ok) {
			const error = await response.json();
			throw new Error(error.detail);
		}
	} catch(error) {
		if (error instanceof Error) {
			return { error: error.message };
		}

		return { error: error as string };
	}

	revalidatePath('/accounts/ai-tutor');

	return { message: "AI tutor configuration saved." };
}
