'use client';

import { useState } from 'react';
import { toast } from 'sonner';
import { Input } from '../ui/input';
import { Label } from '../ui/label';
import ActionButton from '../action-button';
import {
	Select,
	SelectContent,
	SelectItem,
	SelectTrigger,
	SelectValue
} from '../ui/select';
import { saveInstitutionAIConfig } from '@/app/(actions)/institution-ai-config-actions';
import type { InstitutionAIConfigStateType } from '@/lib/fetch-data/fetch-institution-ai-config';
import AIConfigStatusBadge from './ai-config-status-badge';

interface InstitutionAIConfigFormProps {
	aiConfig: InstitutionAIConfigStateType;
}

// Backend ModelFactory currently supports these providers.
const PROVIDERS = [
	{ value: 'openai', label: 'OpenAI' },
	{ value: 'anthropic', label: 'Anthropic' }
];

const InstitutionAIConfigForm = ({
	aiConfig
}: InstitutionAIConfigFormProps) => {
	const [provider, setProvider] = useState<string>(
		aiConfig.provider ?? 'openai'
	);

	const handleSave = async (formData: FormData) => {
		const result = await saveInstitutionAIConfig(formData);

		if (result?.error) {
			toast.error(result.error);
			return;
		}

		toast.success(result.message);
	};

	return (
		<form
			className="flex w-full flex-col items-start gap-6"
			action={handleSave}
			id="saveAIConfigForm"
		>
			<div className="flex w-full flex-col gap-2">
				<Label>Provider</Label>
				<Select value={provider} onValueChange={setProvider}>
					<SelectTrigger>
						<SelectValue placeholder="Select a provider" />
					</SelectTrigger>
					<SelectContent>
						{PROVIDERS.map(p => (
							<SelectItem key={p.value} value={p.value}>
								{p.label}
							</SelectItem>
						))}
					</SelectContent>
				</Select>
				{/* Radix Select is controlled; mirror its value into FormData. */}
				<input type="hidden" name="provider" value={provider} />
			</div>

			<div className="flex w-full flex-col gap-2">
				<Label>Model</Label>
				<Input
					required
					type="text"
					name="model"
					placeholder="e.g. gpt-4o-mini"
					defaultValue={aiConfig.model ?? ''}
				/>
			</div>

			<div className="flex w-full flex-col gap-2">
				<div className="flex w-full flex-row items-center justify-between gap-2">
					<Label>API Key</Label>
					<AIConfigStatusBadge isConfigured={aiConfig.configured} />
				</div>
				<Input
					required
					type="password"
					name="apiKey"
					autoComplete="off"
					placeholder={
						aiConfig.configured
							? 'Enter a new key to replace the stored one'
							: 'Paste your provider API key'
					}
				/>
				<p className="text-sm text-muted-foreground">
					The key is validated on save, encrypted at rest, and never
					shown again.{' '}
					{aiConfig.configured
						? 'A key is currently configured.'
						: 'No key configured yet.'}
				</p>
			</div>

			<ActionButton
				className="self-center"
				text="Save"
				disabledText="Saving..."
				formId="saveAIConfigForm"
			/>
		</form>
	);
};

export default InstitutionAIConfigForm;
