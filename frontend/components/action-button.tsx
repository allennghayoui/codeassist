'use client';

import { useFormStatus } from 'react-dom';
import { Button, type ButtonVariantType } from '@/components/ui/button';
import { Loader2 } from 'lucide-react';
import DeleteConfirmationDialog from './delete-confirmation-dialog';
import { cn } from '@/lib/utils';

interface ActionButtonProps {
	text: string;
	formId: string;
	variant?: ButtonVariantType;
	disabled?: boolean;
	disabledText: string;
	className?: string;
	askForConfirmation?: boolean;
}

const ActionButton = ({
	text,
	variant = 'default',
	disabled = false,
	formId,
	disabledText,
	className,
	askForConfirmation = false
}: ActionButtonProps) => {
	const { pending } = useFormStatus();

	return (
		<>
			{askForConfirmation ? (
				<DeleteConfirmationDialog
					disabled={disabled}
					formId={formId}
					pending={pending}
					text={text}
					disabledText={disabledText}
					className={className}
				/>
			) : (
				<Button
					variant={variant}
					className={cn('w-40', className)}
					form={formId}
					disabled={pending || disabled}
					type="submit"
				>
					{pending ? (
						<>
							<Loader2 className="size-4 animate-spin" />
							{disabledText}
						</>
					) : (
						text
					)}
				</Button>
			)}
		</>
	);
};

export default ActionButton;
