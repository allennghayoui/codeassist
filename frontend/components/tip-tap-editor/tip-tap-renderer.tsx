import { generateHTML } from '@tiptap/html';
import { useMemo } from 'react';
import { extensions } from './extensions';
import { EditorContent, useEditor } from '@tiptap/react';
import { cn } from '@/lib/utils';
import xss from 'xss';

interface TipTapRendererProps {
	content: string;
	className?: string;
}

const TipTapRenderer = ({ content, className }: TipTapRendererProps) => {
	const HTMLContent = useMemo(() => {
		const jsonContent = JSON.parse(content);
		return xss(generateHTML(jsonContent, extensions));
	}, [content]);

	const editor = useEditor({
		editable: false,
		content: HTMLContent,
		extensions: extensions,
		editorProps: {
			attributes: {
				class: cn(
					className,
					'prose prose-sm sm:prose-base !max-w-none overflow-y-auto hidden-scrollbar !w-[1000px] focus:outline-none'
				)
			}
		}
	});

	if (!editor) return null;

	return <EditorContent editor={editor} />;
};

export default TipTapRenderer;
