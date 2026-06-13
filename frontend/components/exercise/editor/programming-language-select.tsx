import { useExerciseEditorStore } from '@/components/providers/exercise-editor-provider';
import {
	Select,
	SelectContent,
	SelectGroup,
	SelectItem,
	SelectTrigger,
	SelectValue
} from '@/components/ui/select';
import {
	PROGRAMMING_LANGUAGE_ENUM,
	ProgrammingLanguageType
} from '@/lib/types/entity-types';

const ProgrammingLanguageSelect = () => {
	const { programmingLanguage, setProgrammingLanguage } =
		useExerciseEditorStore(state => state);

	const programmingLanguages = Object.keys(
		PROGRAMMING_LANGUAGE_ENUM
	) as Array<keyof typeof PROGRAMMING_LANGUAGE_ENUM>;

	return (
		<Select
			value={programmingLanguage}
			onValueChange={value =>
				setProgrammingLanguage(value as ProgrammingLanguageType)
			}
		>
			<SelectTrigger>
				<SelectValue placeholder="Select programming language" />
			</SelectTrigger>
			<SelectContent>
				<SelectGroup>
					{programmingLanguages.map(
						(lang: keyof typeof PROGRAMMING_LANGUAGE_ENUM) => (
							<SelectItem
								key={lang}
								value={lang}
								disabled={
									lang !== PROGRAMMING_LANGUAGE_ENUM.PYTHON
								}
							>
								{lang === PROGRAMMING_LANGUAGE_ENUM.PYTHON
									? lang
									: lang + ' (coming soon)'}
							</SelectItem>
						)
					)}
				</SelectGroup>
			</SelectContent>
		</Select>
	);
};

export default ProgrammingLanguageSelect;
