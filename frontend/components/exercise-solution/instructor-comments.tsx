'use client';

import Tiptap from '../tip-tap-editor/tip-tap-editor';
import TipTapRenderer from '../tip-tap-editor/tip-tap-renderer';
import { JSONContent } from '@tiptap/core';

interface InstructorCommentsProps {
	initialInstructorComments?: string;
	className?: string;
	readOnly: boolean;
	onChange?: (content: JSONContent) => void;
}

const InstructorComments = ({
	initialInstructorComments,
	className,
	readOnly,
	onChange
}: InstructorCommentsProps) => {
	if (initialInstructorComments && readOnly) {
		return (
			<div className="flex flex-col gap-4" id="instructor-comments">
				<h2 className="text-2xl font-bold">Instructor Comments:</h2>
				<TipTapRenderer
					className={className}
					content={initialInstructorComments}
				/>
			</div>
		);
	}

	if (!readOnly && onChange) {
		return (
			<div
				className="flex w-full flex-col gap-4"
				id="instructor-comments"
			>
				<h2 className="text-2xl font-bold">Instructor Comments:</h2>
				<Tiptap
					className="h-[300px]"
					placeholder="Add some comments..."
					content={initialInstructorComments}
					onChange={onChange}
				/>
			</div>
		);
	}
};

export default InstructorComments;
