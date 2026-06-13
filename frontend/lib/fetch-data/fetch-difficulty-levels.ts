import { UnauthorizedError } from "../exceptions";
import type { DifficultyLevelType } from "../types/entity-types";
import { getSessionCookie } from "@/lib/auth-utils";

export async function fetchDifficultyLevels(): Promise<DifficultyLevelType[]> {
    const sessionCookie = getSessionCookie();

	const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/difficulty_levels/all/`,
        {
            headers: {
                Cookie: `id=${sessionCookie?.value}`
            },
            cache: 'no-store',
        }
    );

    if (response.status === 401) throw new UnauthorizedError;

	return response.json();
}