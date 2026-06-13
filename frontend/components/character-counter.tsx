interface CharacterCounterProps {
	currentCharacterCount?: number;
	maxCharacterCount: number;
}

const CharacterCounter = ({
	currentCharacterCount,
	maxCharacterCount
}: CharacterCounterProps) => {
	return (
		<span className="absolute bottom-1 right-2 text-sm">
			{currentCharacterCount ? currentCharacterCount : 0} /{' '}
			{maxCharacterCount}
		</span>
	);
};

export default CharacterCounter;
