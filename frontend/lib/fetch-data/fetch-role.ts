import { getSessionCookie } from "../auth-utils";
import { UnauthorizedError } from "../exceptions";
import { RoleType } from "../types/entity-types"

export async function fetchInstitutionRoles(): Promise<RoleType[]> {
	const sessionCookie = getSessionCookie();

	if (!sessionCookie) throw new UnauthorizedError;

	const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/roles/all/`,
		{
			cache: 'no-store',
			headers: {
				Cookie: `id=${sessionCookie.value}`
			}
		}
	)

	if (response.status === 401) throw new UnauthorizedError;

	return response.json();
}