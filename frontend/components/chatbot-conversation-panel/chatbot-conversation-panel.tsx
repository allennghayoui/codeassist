'use client';

import { useEffect, useRef } from 'react';

import HintForm from './hint-form';
import ChatbotConversationMessage from './chatbot-conversation-message';

import type {
	ChatbotConversationType,
	ExerciseType
} from '@/lib/types/entity-types';

interface ChatbotConversationPanelProps {
	disabled?: boolean;
	tutorAvailable?: boolean;
	exercise: ExerciseType;
	chatbotConversation: ChatbotConversationType | null;
}

const ChatbotConversationPanel = ({
	disabled,
	tutorAvailable = true,
	exercise,
	chatbotConversation
}: ChatbotConversationPanelProps) => {
	const chatbotConversationRef = useRef<HTMLDivElement | null>(null);

	useEffect(() => {
		// Scroll to the latest message in the conversation on load
		if (chatbotConversationRef.current) {
			chatbotConversationRef.current.scrollTo(
				0,
				chatbotConversationRef.current.scrollHeight
			);
		}
	}, [chatbotConversation]);

	return (
		<div
			className="relative flex h-full flex-col justify-end bg-slate-900"
			id="chatbot-conversation"
		>
			<div className="flex items-center gap-2 border-b border-slate-800 px-4 py-3 text-sm font-semibold text-slate-100">
				AI Tutor
			</div>
			<div
				ref={chatbotConversationRef}
				className="flex flex-1 flex-col gap-6 overflow-y-auto whitespace-pre-wrap p-4"
			>
				{chatbotConversation &&
					chatbotConversation?.chatbotConversationMessages?.map(
						(message, index: number) => (
							<ChatbotConversationMessage
								message={message}
								key={index}
							/>
						)
					)}
			</div>

			{!tutorAvailable && (
				<p className="bg-amber-100 px-6 py-3 text-sm text-amber-900">
					The AI tutor has not been set up for your institution yet.
					Ask your administrator to configure it before you can get
					hints.
				</p>
			)}

			<HintForm
				disabled={disabled || !tutorAvailable}
				exercise={exercise}
				chatbotConversation={chatbotConversation}
			/>
		</div>
	);
};

export default ChatbotConversationPanel;
