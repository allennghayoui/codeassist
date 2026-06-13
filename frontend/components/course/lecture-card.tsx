interface LectureCardProps {
	name: string;
}

const LectureCard = ({ name }: LectureCardProps) => {
	return (
		<div className="flex flex-col items-center justify-center gap-2">
			<h4 className="text-lg font-semibold">{name}</h4>
		</div>
	);
};

export default LectureCard;
