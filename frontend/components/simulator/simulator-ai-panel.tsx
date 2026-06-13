'use client';

import { Dispatch, SetStateAction, useState } from 'react';
import { useSandpack } from '@codesandbox/sandpack-react';
import { toast } from 'sonner';
import { Loader2, Send, Sparkles, Wand2 } from 'lucide-react';

import { Button } from '../ui/button';
import { Textarea } from '../ui/textarea';

import {
	askSimulatorAI,
	type SimulatorAuthorTurn
} from '@/app/(actions)/simulator-actions';
import { SimulatorAIChatMessage } from '@/lib/types/entity-types';

interface SimulatorAIPanelProps {
	aiAvailable: boolean;
	messages: SimulatorAIChatMessage[];
	setMessages: Dispatch<SetStateAction<SimulatorAIChatMessage[]>>;
}

const SimulatorAIPanel = ({
	aiAvailable,
	messages,
	setMessages
}: SimulatorAIPanelProps) => {
	const { sandpack } = useSandpack();
	const [input, setInput] = useState('');
	const [pending, setPending] = useState(false);

	const disabled = !aiAvailable || pending;

	const handleSubmit = async (event: React.FormEvent) => {
		event.preventDefault();
		const trimmed = input.trim();
		if (!trimmed || disabled) return;

		const currentFile = sandpack.files['/App.tsx'];
		const currentCode =
			typeof currentFile === 'string'
				? currentFile
				: (currentFile?.code ?? '');

		const history: SimulatorAuthorTurn[] = messages.map(m => ({
			role: m.role,
			content: m.content
		}));

		setMessages(prev => [...prev, { role: 'user', content: trimmed }]);
		setInput('');
		setPending(true);

		const result = await askSimulatorAI(currentCode, trimmed, history);
		setPending(false);

		if ('error' in result) {
			toast.error(result.error);
			return;
		}

		setMessages(prev => [
			...prev,
			{
				role: 'assistant',
				content: result.message,
				updatedCode: result.updatedCode
			}
		]);
	};

	const applyCode = (code: string) => {
		sandpack.updateFile('/App.tsx', code, true);
		toast.success('App.tsx updated');
	};

	return (
		<aside className="flex h-[700px] w-full flex-col rounded-lg border border-border bg-card shadow-sm">
			<div className="flex items-center gap-2 border-b border-border px-4 py-3">
				<Sparkles className="size-4 text-primary" />
				<span className="text-sm font-semibold text-foreground">
					Simulator AI
				</span>
			</div>

			{!aiAvailable && (
				<p className="bg-amber-100 px-4 py-3 text-xs text-amber-900">
					The AI tutor has not been set up for your institution yet.
					Ask your administrator to configure it.
				</p>
			)}

			<div className="flex flex-1 flex-col items-center justify-between overflow-y-auto p-4">
				{messages.length === 0 ? (
					<div className="flex flex-col items-start gap-2 text-sm text-muted-foreground">
						<Wand2 className="size-5 text-primary" />
						<p>
							Describe the visualisation you want and I&apos;ll
							write the App.tsx for you.
						</p>
						<p className="text-xs">
							e.g. &ldquo;a robot on a 5x5 grid;{' '}
							<code>studentCode</code> calls move() and
							turn()&rdquo;
						</p>
					</div>
				) : (
					<ul className="flex flex-col gap-3">
						{messages.map((m, i) => (
							<li
								key={i}
								className={
									m.role === 'user'
										? 'max-w-[85%] self-end rounded-lg bg-primary px-3 py-2 text-sm text-primary-foreground'
										: 'max-w-[95%] self-start rounded-lg border border-border bg-background px-3 py-2 text-sm text-foreground'
								}
							>
								<p className="whitespace-pre-wrap">
									{m.content}
								</p>
								{m.role === 'assistant' && m.updatedCode && (
									<Button
										variant="default"
										size="sm"
										className="mt-2 h-7 px-2 text-xs"
										onClick={() =>
											applyCode(m.updatedCode!)
										}
									>
										Apply to App.tsx
									</Button>
								)}
							</li>
						))}
						{pending && (
							<li className="max-w-[95%] self-start rounded-lg border border-border bg-background px-3 py-2 text-sm text-muted-foreground">
								<div className="flex items-center gap-2">
									<Loader2 className="size-4 animate-spin" />
									Thinking...
								</div>
							</li>
						)}
					</ul>
				)}
				<p className="text-xs text-red-600">
					NOTE: This conversation will be deleted once you leave this
					page
				</p>
			</div>

			<form
				onSubmit={handleSubmit}
				className="flex items-end gap-2 border-t border-border p-3"
			>
				<Textarea
					className="resize-none"
					minRows={2}
					maxRows={5}
					disabled={disabled}
					placeholder={
						aiAvailable
							? 'Describe the visualisation...'
							: 'AI not configured'
					}
					value={input}
					onChange={e => setInput(e.target.value)}
					onKeyDown={e => {
						if (e.key === 'Enter' && !e.shiftKey) {
							e.preventDefault();
							(
								e.currentTarget.form as HTMLFormElement | null
							)?.requestSubmit();
						}
					}}
				/>
				<Button
					type="submit"
					size="icon"
					disabled={disabled || !input.trim()}
					aria-label="Send"
				>
					{pending ? (
						<Loader2 className="size-4 animate-spin" />
					) : (
						<Send className="size-4" />
					)}
				</Button>
			</form>
		</aside>
	);
};

export default SimulatorAIPanel;
