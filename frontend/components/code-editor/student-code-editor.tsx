'use client';

import { editor } from 'monaco-editor';
import Editor, { DiffEditor } from '@monaco-editor/react';

import OutputConsole from '../output-console';

import type * as Monaco from 'monaco-editor/esm/vs/editor/editor.api';
import { useExerciseSolutionStore } from '../providers/exercise-solution-provider';

interface StudentCodeEditorProps {
	readOnly?: boolean;
	className?: string;
	height?: number;
	width?: number;
	code?: string;
	theme?: 'light' | 'dark';
	isOutputOpen: boolean;
	setIsOutputOpen: (isOutputOpen: boolean) => void;
	handleDiffEditorDidMount: (
		editor: editor.IStandaloneDiffEditor,
		monaco: typeof Monaco
	) => void;
	handleCodeEditorDidMount: (
		editor: editor.IStandaloneCodeEditor,
		monaco: typeof Monaco
	) => void;
}

const StudentCodeEditor = ({
	readOnly = false,
	height,
	width,
	code,
	className,
	isOutputOpen,
	setIsOutputOpen,
	handleDiffEditorDidMount,
	handleCodeEditorDidMount
}: StudentCodeEditorProps) => {
	const { changeModifiedSolutionCode, modifiedSolutionCode } =
		useExerciseSolutionStore(state => state);

	return (
		<div className="relative">
			<DiffEditor
				className="hidden"
				width={0}
				height={0}
				original={code}
				modified={modifiedSolutionCode}
				language="python"
				onMount={handleDiffEditorDidMount}
			/>
			<Editor
				options={{ readOnly: readOnly }}
				className={className}
				theme="vs-dark"
				height={height}
				width={width}
				value={code}
				defaultLanguage="python"
				onChange={changeModifiedSolutionCode}
				onMount={handleCodeEditorDidMount}
			/>

			<OutputConsole
				isOutputOpen={isOutputOpen}
				setIsOutputOpen={setIsOutputOpen}
			/>
		</div>
	);
};

export default StudentCodeEditor;
