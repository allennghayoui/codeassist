import { redirect } from "next/navigation";
import { getSessionCookie } from "../auth-utils";
import { UnauthorizedError } from "../exceptions";

export type InstitutionAIConfigStateType = {
	configured: boolean;
	provider?: string | null;
	model?: string | null;
};

// GET /institution_ai_config — current AI-tutor config state for the calling
// admin's institution. SECURITY: never returns the API key (provider/model +
// `configured` flag only). Unconfigured institutions return `configured: false`.
export async function fetchInstitutionAIConfig(): Promise<InstitutionAIConfigStateType> {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie) redirect('/login');

	const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/institution_ai_config`, {
		cache: 'no-store',
		headers: {
			Cookie: `id=${sessionCookie.value}`
		}
	});

	if (response.status === 401) throw new UnauthorizedError;

	if (!response.ok) {
		const error = await response.json();
		throw new Error(error.detail);
	}

	return response.json();
}
