import { getSessionCookie } from "@/lib/auth-utils"
import { UnauthorizedError } from "../exceptions";
import { redirect } from "next/navigation";
import { ChatbotConversationType } from "../types/entity-types";

export async function fetchChatbotConversation(exerciseId: number): Promise<ChatbotConversationType | null> {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) redirect('/login')

	const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/chatbot_conversations?targetExerciseId=${exerciseId}`,
        {
            cache: 'no-store',
            headers: {
                Cookie: `id=${sessionCookie.value}`
            },
        }
    );

    if (response.status === 401) throw new UnauthorizedError;

    if (response.status === 404) return null;

	return response.json();
}