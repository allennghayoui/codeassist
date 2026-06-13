import { Editor, useCurrentEditor } from '@tiptap/react';

import { cn } from '@/lib/utils';
import { FaUndoAlt, FaRedoAlt } from 'react-icons/fa';
import {
	FaBold,
	FaItalic,
	FaStrikethrough,
	FaCode,
	FaParagraph,
	FaListUl,
	FaListOl,
	FaUnderline,
	FaSuperscript,
	FaSubscript
} from 'react-icons/fa6';
import { BiCodeBlock } from 'react-icons/bi';

import EditorMenuBarItem from './editor-menu-bar-item';

const EditorMenuBar = () => {
	const { editor } = useCurrentEditor();

	if (!editor) {
		return null;
	}

	return (
		<div className="flex w-full items-center justify-between gap-4">
			<EditorMenuBarItem
				toolTipText="Bold"
				onClick={() => editor.chain().focus().toggleBold().run()}
				disabled={!editor.can().chain().focus().toggleBold().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('bold')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<FaBold />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Italic"
				onClick={() => editor.chain().focus().toggleItalic().run()}
				disabled={!editor.can().chain().focus().toggleItalic().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('italic')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<FaItalic />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Underline"
				onClick={() => editor.chain().focus().toggleUnderline().run()}
				disabled={!editor.can().chain().focus().toggleUnderline().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('underline')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<FaUnderline />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Strikethrough"
				onClick={() => editor.chain().focus().toggleStrike().run()}
				disabled={!editor.can().chain().focus().toggleStrike().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('strike')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<FaStrikethrough />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Inline Code"
				onClick={() => editor.chain().focus().toggleCode().run()}
				disabled={!editor.can().chain().focus().toggleCode().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('code')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<FaCode />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Codeblock (`Shift + Enter` to exit)"
				onClick={() => editor.chain().focus().toggleCodeBlock().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('codeBlock')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<BiCodeBlock />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Paragraph"
				onClick={() => editor.chain().focus().setParagraph().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('paragraph')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<FaParagraph />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Heading 1"
				onClick={() =>
					editor.chain().focus().toggleHeading({ level: 1 }).run()
				}
				className={cn(
					'border-2 border-border px-2',
					editor.isActive('heading', { level: 1 })
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				H1
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Heading 2"
				onClick={() =>
					editor.chain().focus().toggleHeading({ level: 2 }).run()
				}
				className={cn(
					'border-2 border-border px-2',
					editor.isActive('heading', { level: 2 })
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				H2
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Heading 3"
				onClick={() =>
					editor.chain().focus().toggleHeading({ level: 3 }).run()
				}
				className={cn(
					'border-2 border-border px-2',
					editor.isActive('heading', { level: 3 })
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				H3
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Unordered List"
				onClick={() => editor.chain().focus().toggleBulletList().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('bulletList')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<FaListUl />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Ordered List"
				onClick={() => editor.chain().focus().toggleOrderedList().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('orderedList')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<FaListOl />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Superscript"
				onClick={() => editor.chain().focus().toggleSuperscript().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('superscript')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<FaSuperscript />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Subscript"
				onClick={() => editor.chain().focus().toggleSubscript().run()}
				className={cn(
					'border-2 border-border px-2 py-1',
					editor.isActive('subscript')
						? 'is-active bg-primary text-primary-foreground'
						: 'border-border bg-white text-foreground'
				)}
			>
				<FaSubscript />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Undo"
				onClick={() => editor.chain().focus().undo().run()}
				disabled={!editor.can().chain().focus().undo().run()}
				className={cn(
					'border-2 border-border bg-white px-2 py-1 text-foreground active:bg-primary active:text-primary-foreground'
				)}
			>
				<FaUndoAlt />
			</EditorMenuBarItem>

			<EditorMenuBarItem
				toolTipText="Redo"
				onClick={() => editor.chain().focus().redo().run()}
				disabled={!editor.can().chain().focus().redo().run()}
				className={cn(
					'border-2 border-border bg-white px-2 py-1 text-foreground active:bg-primary active:text-primary-foreground'
				)}
			>
				<FaRedoAlt />
			</EditorMenuBarItem>
		</div>
	);
};

export default EditorMenuBar;
