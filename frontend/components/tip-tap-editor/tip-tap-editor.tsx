'use client';

import { EditorProvider, JSONContent } from '@tiptap/react';
import { extensions } from './extensions';
import EditorMenuBar from './editor-menu-bar';
import Placeholder from '@tiptap/extension-placeholder';
import { cn } from '@/lib/utils';

interface TipTapProps {
	content?: string;
	placeholder?: string;
	onChange: (content: JSONContent) => void;
	className?: string;
}

const Tiptap = ({ content, placeholder, onChange, className }: TipTapProps) => {
	const extensionsWithPlaceHolder = [
		...extensions,
		Placeholder.configure({
			placeholder,
			emptyEditorClass:
				'cursor-text before:content-[attr(data-placeholder)] before:absolute before:top-4 before:left-4 before:text-mauve-11 before:opacity-50 before-pointer-events-none'
		})
	];
	return (
		<div className="flex w-full flex-col items-center gap-4">
			<EditorProvider
				onUpdate={({ editor }) => onChange(editor.getJSON())}
				editorProps={{
					attributes: {
						class: cn(
							'prose p-4 dark:prose-invert prose-sm sm:prose-base !max-w-none overflow-y-auto hidden-scrollbar w-full h-[500px] bg-white border-2 border-border focus:outline-none',
							className
						)
					}
				}}
				extensions={extensionsWithPlaceHolder}
				content={content ? JSON.parse(content) : undefined}
			>
				<EditorMenuBar />
			</EditorProvider>
		</div>
	);
};

export default Tiptap;
