'use client';

import {
	SandpackCodeEditor,
	SandpackPreview,
	SandpackStack,
	useSandpackNavigation
} from '@codesandbox/sandpack-react';
import { SandpackFileExplorer } from 'sandpack-file-explorer';

const SimulatorCodeEditor = () => {
	return (
		<SandpackStack>
			<div className="flex h-[700px] items-center border-2 border-zinc-600">
				<div className="sandpack-file-explorer-parent h-full">
					<SandpackFileExplorer />
				</div>
				<SandpackCodeEditor
					className="!h-full"
					showLineNumbers
					showInlineErrors
					showTabs
					closableTabs
					wrapContent
					initMode="lazy"
				/>
			</div>
			<SandpackPreview
				className="!h-60"
				aria-orientation="horizontal"
				showOpenInCodeSandbox={false}
				showRefreshButton={false}
				actionsChildren={
					<div className="flex items-center gap-4 font-semibold text-zinc-800">
						<RefreshButton />
					</div>
				}
			/>
		</SandpackStack>
	);
};

export default SimulatorCodeEditor;

const RefreshButton = () => {
	const { refresh } = useSandpackNavigation();

	return (
		<button
			className="rounded-lg bg-zinc-800 px-4 py-1 text-white"
			onClick={() => refresh()}
		>
			Refresh
		</button>
	);
};
