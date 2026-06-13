'use client';

import { useSandpack, SandpackFiles } from '@codesandbox/sandpack-react';
import SimulatorCodeEditor from './simulator-code-editor';
import {
	SimulatorAIChatMessage,
	SimulatorType
} from '@/lib/types/entity-types';
import ActionButton from '@/components/action-button';
import { Input } from '../ui/input';
import {
	deleteSimulator,
	saveSimulator
} from '@/app/(actions)/simulator-actions';
import { toast } from 'sonner';
import SimulatorAIPanel from './simulator-ai-panel';
import { useState } from 'react';

interface SimulatorEditorProps {
	simulator?: SimulatorType;
	aiAvailable: boolean;
}

const SimulatorEditor = ({ simulator, aiAvailable }: SimulatorEditorProps) => {
	const { sandpack } = useSandpack();
	const [messages, setMessages] = useState<SimulatorAIChatMessage[]>([]);

	return (
		<div className="flex size-full flex-col items-start gap-10">
			<div className="flex w-full flex-row items-end justify-between">
				<form
					className="flex w-full flex-col items-start"
					id="saveSimulatorForm"
					action={async formData => {
						const { files } = sandpack;

						formData.set('appCode', JSON.stringify(files));

						const result = await saveSimulator(
							formData,
							simulator?.simulatorId
						);

						if (result.error) {
							toast.error(result.error);
							return;
						}
						toast.success(result.message);
					}}
				>
					<label className="text-lg font-semibold text-zinc-800">
						Simulator Name
					</label>
					<Input
						required
						type="text"
						placeholder="Name"
						name="simulatorName"
						className="w-1/2 bg-white text-lg font-semibold text-zinc-800 focus:bg-white"
						defaultValue={simulator?.name}
					/>
				</form>
				<div className="flex w-[39.5rem] flex-row items-center justify-between">
					<ActionButton
						text="Save"
						formId="saveSimulatorForm"
						disabledText={'Saving...'}
					/>

					{simulator?.simulatorId && (
						<form
							id="deleteSimulatorForm"
							action={async () => {
								const result = await deleteSimulator(
									simulator?.simulatorId
								);

								if (result.error) {
									toast.error('ERROR', {
										description: result.error.toString()
									});
								}
							}}
						>
							<ActionButton
								text="Delete"
								formId="deleteSimulatorForm"
								disabledText={'Deleting...'}
								askForConfirmation
							/>
						</form>
					)}
				</div>
			</div>

			<div className="flex w-full flex-row items-start gap-4">
				<SimulatorCodeEditor />

				<div className="flex h-full w-[40rem] flex-col items-center gap-24">
					<SimulatorAIPanel
						messages={messages}
						setMessages={setMessages}
						aiAvailable={aiAvailable}
					/>
				</div>
			</div>
		</div>
	);
};

export default SimulatorEditor;
