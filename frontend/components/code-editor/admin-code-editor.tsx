import Editor, { Monaco } from '@monaco-editor/react';
import { editor } from 'monaco-editor';

interface AdminCodeEditorProps {
	code?: string;
	setModifiedCode: (code?: string) => void;
	onMount?: (editor: editor.IStandaloneCodeEditor, monaco: Monaco) => void;
}

const AdminCodeEditor = ({
	code,
	setModifiedCode,
	onMount
}: AdminCodeEditorProps) => {
	return (
		<Editor
			theme="vs-dark"
			height={500}
			width={1000}
			defaultLanguage="python"
			defaultValue={code}
			onChange={setModifiedCode}
			onMount={onMount}
		/>
	);
};

export default AdminCodeEditor;
