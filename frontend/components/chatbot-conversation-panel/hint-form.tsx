'use client';

import React, { KeyboardEventHandler } from 'react';
import { useState } from 'react';

import { Textarea } from '../ui/textarea';
import DeleteConversation from './delete-conversation';
import {
	askForHint,
	deleteChatbotConversation
} from '@/app/(actions)/chatbot-conversation-actions';

import {
	ChatbotConversationType,
	ExerciseType
} from '@/lib/types/entity-types';
import ActionButton from '../action-button';
import { toast } from 'sonner';
import { useParams } from 'next/navigation';
import { useExerciseSolutionStore } from '../providers/exercise-solution-provider';

interface HintFormProps {
	disabled?: boolean;
	exercise: ExerciseType;
	chatbotConversation: ChatbotConversationType | null;
}

const HintForm = ({
	disabled,
	exercise,
	chatbotConversation
}: HintFormProps) => {
	const params: { courseURI: string; exerciseURI: string } = useParams();

	const { modifiedSolutionCode } = useExerciseSolutionStore(state => state);

	const [studentQuery, setStudentQuery] = useState('');

	const handleTextAreaAutoSize: KeyboardEventHandler<
		HTMLTextAreaElement
	> = event => {
		if (event.key === 'Enter' && !event.shiftKey) {
			event.preventDefault();
			(event.target as HTMLTextAreaElement).form?.requestSubmit();
		}
	};

	return (
		<>
			<form
				id="askForHintForm"
				action={async formData => {
					formData.set('courseURI', params.courseURI as string);
					formData.set('exerciseURI', params.exerciseURI as string);
					formData.set('studentQuery', studentQuery as string);
					formData.set(
						'studentCode',
						(modifiedSolutionCode ?? '') as string
					);

					const result = await askForHint(
						formData,
						chatbotConversation?.chatbotConversationId
					);

					if (result?.error) {
						toast.error(result.error);
						return;
					}

					setStudentQuery('');
				}}
				className="flex w-full items-center gap-2 border-t border-slate-800 bg-slate-900 p-4"
			>
				<Textarea
					className="hidden-scrollbar resize-none overflow-auto rounded-xl border-none bg-white font-medium text-foreground placeholder:text-muted-foreground"
					required
					disabled={disabled}
					rows={1}
					form="askForHintForm"
					placeholder="Ask for a hint..."
					value={studentQuery}
					onChange={event => setStudentQuery(event.target.value)}
					onKeyDown={handleTextAreaAutoSize}
				/>

				<ActionButton
					className="w-auto px-5"
					text={'Send'}
					disabled={disabled}
					formId={'askForHintForm'}
					disabledText={'Sending...'}
				/>

				<DeleteConversation />
			</form>
			<form
				id="deleteChatbotConversationForm"
				action={async formData => {
					const result = await deleteChatbotConversation(
						exercise.exerciseId!
					);

					if (result?.error) {
						toast.error(result.error);
						return;
					}

					toast.success('Successfully deleted chatbot conversation');
				}}
			></form>
		</>
	);
};

export default HintForm;
