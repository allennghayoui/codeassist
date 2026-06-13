'use server';

import { getSessionCookie } from "@/lib/auth-utils";
import { UnauthorizedError } from "@/lib/exceptions";
import { revalidatePath } from "next/cache";

export async function saveRole(formData: FormData, roleId?: number) {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError("Session expired please login again.");

    try {
        const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/roles${roleId ? `/${roleId}` : ''}`,
            {
                method: roleId ? 'PUT' : 'POST',
                cache: 'no-store',
                headers: {
                    Cookie: `id=${sessionCookie.value}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    name: formData.get('roleName'),
                    permissions: JSON.parse(formData.get('permissions') as string)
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

    if (roleId) return { message: `Role "${formData.get('roleName')}" saved` }

    return { message: `Role "${formData.get('roleName')}" added` };
}


export async function deleteRole(roleId: number) {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError("Session expired please login again.");

    try {
        const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/roles/${roleId}`,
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
