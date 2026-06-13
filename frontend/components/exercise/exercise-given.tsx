import TipTapRenderer from '../tip-tap-editor/tip-tap-renderer';

interface ExerciseGivenProps {
	exerciseGiven?: string;
}

const ExerciseGiven = ({ exerciseGiven }: ExerciseGivenProps) => {
	if (!exerciseGiven) throw new Error('Missing exercise given!');

	return (
		<div id="exercise-given" className="flex flex-col gap-4">
			<TipTapRenderer content={exerciseGiven} />
		</div>
	);
};

export default ExerciseGiven;
