import MarkdownFormatter from '../markdown/markdown-formatter';

import type { ChatbotConversationMessageType } from '@/lib/types/entity-types';

interface ChatbotConversationMessageProps {
	message: ChatbotConversationMessageType;
}

const ChatbotConversationMessage = ({
	message
}: ChatbotConversationMessageProps) => {
	return (
		<div
			className={
				message.role === 'user'
					? 'flex flex-col items-end'
					: 'flex flex-col items-start'
			}
		>
			{message.role === 'user' ? (
				<div
					className="flex max-w-60 rounded-xl bg-blue-700 px-4 py-2 text-left text-white"
					id="student-message"
				>
					<p>{message.content}</p>
				</div>
			) : (
				<div className="max-w-80 rounded-xl bg-white px-4 py-2 text-left">
					<MarkdownFormatter markdownText={message.content} />
				</div>
			)}
		</div>
	);
};

export default ChatbotConversationMessage;
