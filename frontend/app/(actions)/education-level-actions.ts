'use server';

import { getSessionCookie } from "@/lib/auth-utils";
import { UnauthorizedError } from "@/lib/exceptions";
import { revalidatePath } from "next/cache";

export async function saveEducationLevel(formData: FormData, educationLevelId?: number) {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError("Session expired please login again.");

    try {
        const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/education_levels${educationLevelId ? `/${educationLevelId}` : ''}`,
            {
                method: educationLevelId ? 'PUT' : 'POST',
                cache: 'no-store',
                headers: {
                    Cookie: `id=${sessionCookie.value}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    name: formData.get('educationLevelName')
                })
            }
        )

        if (response.status === 401) throw new UnauthorizedError;

        if (!response.ok) {
            const error = await response.json()
            throw new Error(error.detail)
        };

    } catch(error) {
        if (error instanceof Error) {
            return { error: error.message };
        }

        return { error: error as string }
    }

    revalidatePath('/accounts');

    if (!educationLevelId) {
        return {
            message:`Successfully added ${formData.get('educationLevelName')} to education levels.`
        }
    }

    return { message: "Successfully saved changes."}
}


export async function deleteEducationLevel(educationLevelId: number) {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError("Session expired please login again.");

    try {
        const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/education_levels/${educationLevelId}`,
            {
                method: 'DELETE',
                cache: 'no-store',
                headers: {
                    Cookie: `id=${sessionCookie.value}`
                }
            }
        )

        if (response.status === 401) throw new UnauthorizedError;

        if (!response.ok) {
            const error = await response.json();

            throw new Error(error.detail);
        }

    } catch(error) {
        if (error instanceof Error) {
            return { error: error.message }
        }

        return { error: error as string }
    }

    revalidatePath('/accounts');

    return { message: "Successfully deleted." }
}