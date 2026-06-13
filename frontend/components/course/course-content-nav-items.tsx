import Link from 'next/link';

import {
	Accordion,
	AccordionContent,
	AccordionItem,
	AccordionTrigger
} from '../ui/accordion';
import type { ExerciseType, LectureType } from '@/lib/types/entity-types';
import { Button } from '../ui/button';
import { logout } from '@/app/(actions)/auth-actions';
import { buildMetadataURI } from '@/lib/utils';

interface CourseContentNavItemsProps {
	lectures: Partial<LectureType>[];
	exercises: Partial<ExerciseType>[];
}

const CourseContentNavItems = ({
	lectures,
	exercises
}: CourseContentNavItemsProps) => {
	return (
		<Accordion
			type="multiple"
			className="hidden-scrollbar flex h-full w-80 flex-col items-center justify-between overflow-y-auto border-r border-slate-800 bg-slate-900 px-2 text-slate-100"
		>
			<div className="z-20 w-full">
				<AccordionItem
					value="lectures"
					className="flex w-full flex-col items-center"
				>
					<AccordionTrigger>Lectures</AccordionTrigger>
					<AccordionContent>
						{lectures.length !== 0 ? (
							<ul className="flex w-full flex-col items-stretch gap-1 px-2">
								{lectures.map(lecture => (
									<Link
										className="block w-full rounded-md px-3 py-2 text-center text-sm text-slate-300 transition-colors hover:bg-white/10 hover:text-white"
										key={lecture.lectureId}
										href={`../lectures/${buildMetadataURI(lecture.name!, lecture.lectureId!)}`}
									>
										<li>{lecture.name}</li>
									</Link>
								))}
							</ul>
						) : (
							<p className="text-center text-slate-400">
								No lectures
							</p>
						)}
					</AccordionContent>
				</AccordionItem>
				<AccordionItem
					value="exercises"
					className="flex w-full flex-col items-center"
				>
					<AccordionTrigger>Exercises</AccordionTrigger>
					<AccordionContent>
						{exercises.length !== 0 ? (
							<ul className="flex w-full flex-col items-stretch gap-1 px-2">
								{exercises.map(exercise => (
									<Link
										className="block w-full rounded-md px-3 py-2 text-center text-sm text-slate-300 transition-colors hover:bg-white/10 hover:text-white"
										key={exercise.exerciseId}
										href={`../exercises/${buildMetadataURI(exercise.title!, exercise.exerciseId!)}`}
									>
										<li>{exercise.title}</li>
									</Link>
								))}
							</ul>
						) : (
							<p className="text-center text-slate-400">
								No exercises
							</p>
						)}
					</AccordionContent>
				</AccordionItem>
			</div>
			<div className="flex flex-col gap-6 py-10">
				<Button
					asChild
					variant={'default'}
					className="w-52 text-lg font-semibold"
				>
					<Link href={'/'}>Home</Link>
				</Button>
				<form
					action={async () => {
						'use server';
						await logout();
					}}
				>
					<Button
						className="w-52 text-lg font-semibold"
						variant={'default'}
						type="submit"
					>
						Logout
					</Button>
				</form>
			</div>
		</Accordion>
	);
};

export default CourseContentNavItems;
