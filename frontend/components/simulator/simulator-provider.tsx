'use client';

import { SandpackFiles, SandpackProvider } from '@codesandbox/sandpack-react';

interface SimulatorProviderProps {
	children: React.ReactNode;
	appCode?: SandpackFiles;
	autoRun: boolean;
}

const SimulatorProvider = ({
	children,
	appCode,
	autoRun = false
}: SimulatorProviderProps) => {
	return (
		<SandpackProvider
			className="!h-full !w-full"
			files={typeof appCode === 'string' ? JSON.parse(appCode) : appCode}
			template="react-ts"
			theme="dark"
			options={{ autorun: autoRun }}
		>
			{children}
		</SandpackProvider>
	);
};

export default SimulatorProvider;
