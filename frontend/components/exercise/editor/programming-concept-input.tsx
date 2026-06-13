'use client';

import { useExerciseEditorStore } from '@/components/providers/exercise-editor-provider';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { FormEvent, useState } from 'react';
import { toast } from 'sonner';

const ProgrammingConceptInput = () => {
	const {
		programmingConcepts,
		addProgrammingConcept,
		removeProgrammingConcept
	} = useExerciseEditorStore(state => state);

	const [inputValue, setInputValue] = useState<string>('');

	const handleAddConcept = (e: FormEvent) => {
		e.preventDefault();

		for (const programmingConcept of programmingConcepts) {
			if (
				programmingConcept.name.toLowerCase() ===
				inputValue.toLowerCase()
			) {
				toast.warning(
					'You cannot add the same programming concept more than once'
				);
				return;
			}
		}

		addProgrammingConcept(inputValue);

		setInputValue('');
	};

	const handleRemoveConcept = (e: FormEvent, conceptToRemove: string) => {
		e.preventDefault();

		removeProgrammingConcept(conceptToRemove);
	};

	return (
		<div className="flex w-full flex-col gap-2">
			<form className="flex items-center gap-4">
				<Input
					className="bg-white text-base font-semibold text-foreground"
					value={inputValue}
					placeholder="Enter a programming concept"
					onChange={e => setInputValue(e.target.value)}
				/>
				<Button
					className="w-20 bg-primary text-primary-foreground"
					onClick={handleAddConcept}
					variant="outline"
					type="submit"
				>
					Add
				</Button>
			</form>

			<div className="flex flex-wrap items-center gap-2">
				{programmingConcepts?.map(concept => (
					<div
						className="flex items-center gap-2 rounded-md bg-primary px-2 py-1 text-white"
						key={concept.name}
					>
						{concept.name}
						<Button
							onClick={event =>
								handleRemoveConcept(event, concept.name)
							}
							className="h-0 p-0 hover:scale-125 hover:text-white"
						>
							&times;
						</Button>
					</div>
				))}
			</div>
		</div>
	);
};

export default ProgrammingConceptInput;
