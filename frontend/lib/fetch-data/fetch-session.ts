import { redirect } from "next/navigation";
import { getSessionCookie } from "../auth-utils";
import { SessionType } from "../types/auth-types";

export async function fetchSession(): Promise<SessionType> {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) redirect("/login");

    try {
        const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/auth/me`,
            {
                cache: 'no-store',
                headers: {
                    'Content-Type': 'application/json',
                    Cookie: `id=${sessionCookie.value}`
                },
                credentials: 'include',
                next: {tags: ['session']}
            },
        )
    
        if (response.status === 401) redirect('/login')
    
        if (!response.ok) {
            throw Error(`Unexpected Error: ${response.statusText}`);
        }
    
        const session = await response.json();
    
        return session
    } catch (error) {
        console.error(error);
        throw error;
    }
}