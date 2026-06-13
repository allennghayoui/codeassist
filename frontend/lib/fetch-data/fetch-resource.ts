import { getSessionCookie } from "../auth-utils";
import { UnauthorizedError } from "../exceptions";

export async function fetchResources() {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError;

    const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/resources/all/`,
        {
            cache: 'no-store',
            headers: {
                Cookie:`id=${sessionCookie.value}`
            }
        }
    )

    if (response.status === 401) throw new UnauthorizedError;

    if (!response.ok) throw new Error(`Unexpected server error: ${response.statusText}`);

    return response.json();
}