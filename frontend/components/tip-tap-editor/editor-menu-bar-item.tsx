'use client';

import {
	Tooltip,
	TooltipContent,
	TooltipProvider,
	TooltipTrigger
} from '@/components/ui/tooltip';

interface EditorMenuBarItemProps {
	children: React.ReactNode;
	toolTipText: string;
	disabled?: boolean;
	className: string;
	onClick: () => boolean;
}

const EditorMenuBarItem = ({
	children,
	toolTipText,
	disabled,
	className,
	onClick
}: EditorMenuBarItemProps) => {
	return (
		<TooltipProvider>
			<Tooltip>
				<TooltipTrigger asChild>
					<button
						className={className}
						disabled={disabled}
						onClick={onClick}
					>
						{children}
					</button>
				</TooltipTrigger>
				<TooltipContent
					side="bottom"
					className="bg-primary text-primary-foreground"
				>
					<p>{toolTipText}</p>
				</TooltipContent>
			</Tooltip>
		</TooltipProvider>
	);
};

export default EditorMenuBarItem;
