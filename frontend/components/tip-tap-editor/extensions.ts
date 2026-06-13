import StarterKit from '@tiptap/starter-kit';
import TextStyle from '@tiptap/extension-text-style';
import ListItem from '@tiptap/extension-list-item';
import Underline from '@tiptap/extension-underline';
import CharacterCount from '@tiptap/extension-character-count';
import Superscript from '@tiptap/extension-superscript';
import Subscript from '@tiptap/extension-subscript';
import Typography from '@tiptap/extension-typography';

export const extensions = [
    Typography,
    Underline,
    Superscript,
    Subscript,
    CharacterCount,
    
    TextStyle.configure({ HTMLAttributes: [ListItem.name] }),
    StarterKit.configure({
        bulletList: {
            keepMarks: true,
            keepAttributes: false,
            HTMLAttributes: { class: "marker:text-foreground" }
        },
        orderedList: {
            keepMarks: true,
            keepAttributes: false,
            HTMLAttributes: { class: "marker:text-foreground" }
        },
        code: {
            HTMLAttributes: {class: "bg-neutral-400 px-2 py-px rounded-md"}
        }
    })
];