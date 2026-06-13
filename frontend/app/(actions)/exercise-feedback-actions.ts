'use server';

import { getSessionCookie } from "@/lib/auth-utils";
import { UnauthorizedError } from "@/lib/exceptions";
import { extractMetadataFromURI } from "@/lib/utils";
import { revalidatePath } from "next/cache";

export async function submitExerciseFeedback(formData: FormData) {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError("Session expired please login again.");

    const courseURI = formData.get('courseURI') as string;
    const { id: exerciseId } = extractMetadataFromURI(formData.get('exerciseURI') as string);

    try {
        const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/exercise_feedbacks?targetExerciseId=${exerciseId}`,
            {
                method: 'POST',
                cache: 'no-store',
                headers: {
                    Cookie: `id=${sessionCookie.value}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    exerciseFeedbackComment: formData.get('exerciseFeedback'),
                    programmingConceptFeedbacks: JSON.parse(formData.get('conceptFeedbacks') as string),
                })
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

    revalidatePath(`courses/${courseURI}`);
}
