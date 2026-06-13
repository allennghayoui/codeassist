'use server';

import { getSessionCookie } from "@/lib/auth-utils";
import { UnauthorizedError } from "@/lib/exceptions";
import { extractMetadataFromURI } from "@/lib/utils";
import { revalidatePath } from "next/cache";


export async function askForHint(formData: FormData, chatbotConversationId?: number) {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError("Session expired please login again.");

    const courseURI = formData.get('courseURI');
    const exerciseURI = formData.get('exerciseURI');

    const { id: exerciseId } = extractMetadataFromURI(exerciseURI as string);

    // Backend: POST /chatbot_conversations/ (create) vs PUT /chatbot_conversations/{id}
    // (update). Both take the camelCase `targetExerciseId` query param.
    const url = chatbotConversationId
        ? `${process.env.NEXT_PUBLIC_API_URL}/chatbot_conversations/${chatbotConversationId}?targetExerciseId=${exerciseId}`
        : `${process.env.NEXT_PUBLIC_API_URL}/chatbot_conversations/?targetExerciseId=${exerciseId}`;

    try {
        const response = await fetch(
            url,
            {
                method: chatbotConversationId ? 'PUT' : 'POST',
                cache: 'no-store',
                headers: {
                    Cookie: `id=${sessionCookie.value}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    studentQuery: formData.get('studentQuery'),
                    studentCode: formData.get('studentCode')
                })
            }
        );

        if (response.status === 401) throw new UnauthorizedError;

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail);
        }

        revalidatePath(`courses/${courseURI}/exercises/${exerciseURI}`);
    } catch(error) {
        if (error instanceof Error) {
            return { error: error.message }
        }

        return { error: error as string }
    }
}


// Backend deletes the calling student's conversation for an exercise, keyed by
// `targetExerciseId` (not a conversation id): DELETE /chatbot_conversations?targetExerciseId=
export async function deleteChatbotConversation(targetExerciseId: number) {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError("Session expired please login again.");

    try {
        const response = await fetch(
            `${process.env.NEXT_PUBLIC_API_URL}/chatbot_conversations?targetExerciseId=${targetExerciseId}`,
            {
                method: 'DELETE',
                cache: 'no-store',
                headers: {
                    Cookie: `id=${sessionCookie.value}`
                },
            }
        );

        if (response.status === 401) throw new UnauthorizedError;

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail);
        }

        revalidatePath(`/`);
    } catch(error) {
        if (error instanceof Error) {
            return { error: error.message }
        }

        return { error: error as string }
    }
}
