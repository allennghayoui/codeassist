import { cookies } from "next/headers";

export function getSessionCookie() {
    const sessionCookie = cookies().get('id');

    return sessionCookie
}