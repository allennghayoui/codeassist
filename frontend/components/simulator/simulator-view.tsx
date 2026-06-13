'use client';

import { SandpackPreview, useSandpack } from '@codesandbox/sandpack-react';
import { useEffect } from 'react';
import { useExerciseSolutionStore } from '../providers/exercise-solution-provider';

const SimulatorView = () => {
	const { sandpack } = useSandpack();
	const codeResult = useExerciseSolutionStore(state => state.codeResult);

	let newEntryCode = '';

	if (
		codeResult &&
		codeResult.outcome.toUpperCase() === 'PASSED' &&
		codeResult.stdout
	) {
		newEntryCode = `import React, { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./styles.css";

import App from "./App";

const newStudentCode = \`${codeResult.stdout}\`

const root = createRoot(document.getElementById("root"));
root.render(
    <StrictMode>
        <App studentCode={newStudentCode} />
    </StrictMode>
);`;
	}

	useEffect(() => {
		if (newEntryCode === '') return;
		sandpack.files['/index.tsx'].code = newEntryCode;
		const client = Object.values(sandpack.clients)[0];
		client.dispatch({ type: 'refresh' });
	}, [codeResult]);

	return (
		<SandpackPreview
			className="!h-full"
			showOpenInCodeSandbox={false}
			showRefreshButton={true}
		/>
	);
};

export default SimulatorView;
