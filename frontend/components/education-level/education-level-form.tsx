'use client';

import { Input } from '../ui/input';
import ActionButton from '../action-button';
import { EducationLevelType } from '@/lib/types/entity-types';

interface EducationLevelFormProps {
	educationLevel?: EducationLevelType;
	onSave: (formData: FormData) => void;
}

const EducationLevelForm = ({
	educationLevel,
	onSave
}: EducationLevelFormProps) => {
	return (
		<form
			className="flex w-full flex-col items-start gap-6"
			action={onSave}
			id="saveEducationLevelForm"
		>
			<div className="flex w-full flex-col gap-2">
				<label>Name</label>
				<Input
					required
					type="text"
					placeholder="Education Level Name"
					defaultValue={educationLevel?.name}
					name="educationLevelName"
				/>
			</div>
			<ActionButton
				className="self-center"
				text={educationLevel ? 'Save' : 'Add'}
				disabledText={educationLevel ? 'Saving...' : 'Adding...'}
				formId={'saveEducationLevelForm'}
			/>
		</form>
	);
};

export default EducationLevelForm;
