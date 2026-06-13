import { redirect } from "next/navigation";
import { getSessionCookie } from "../auth-utils";
import { UnauthorizedError } from "../exceptions";

export async function fetchExerciseFeedbackSummary(exerciseId: number) {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) redirect('/login');

    const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/exercise_feedbacks/summary?targetExerciseId=${exerciseId}`,
        {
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

    return response.json();
}
