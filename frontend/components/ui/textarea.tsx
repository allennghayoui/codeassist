'use client';

import * as React from 'react';

import { cn } from '@/lib/utils';
import TextareaAutosize, {
	TextareaAutosizeProps
} from 'react-textarea-autosize';

const Textarea = React.forwardRef<HTMLTextAreaElement, TextareaAutosizeProps>(
	({ className, ...props }, ref) => {
		return (
			<TextareaAutosize
				className={cn(
					'placeholder:text-muted-foreground flex max-h-52 min-h-10 w-full rounded-md border bg-transparent px-3 py-2 text-sm disabled:cursor-not-allowed disabled:opacity-50',
					className
				)}
				ref={ref}
				{...props}
			/>
		);
	}
);
Textarea.displayName = 'Textarea';

export { Textarea };
