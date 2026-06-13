import { LectureType } from '@/lib/types/entity-types';

interface LectureProps {
	lecture: LectureType;
}

const Lecture = ({ lecture }: LectureProps) => {
	return (
		<object data={lecture.lectureSlidesUri} className="size-full"></object>
	);
};

export default Lecture;
