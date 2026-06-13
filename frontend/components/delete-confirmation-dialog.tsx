import {
	AlertDialog,
	AlertDialogAction,
	AlertDialogCancel,
	AlertDialogContent,
	AlertDialogDescription,
	AlertDialogFooter,
	AlertDialogHeader,
	AlertDialogTitle,
	AlertDialogTrigger
} from '@/components/ui/alert-dialog';
import { cn } from '@/lib/utils';
import { Loader2 } from 'lucide-react';
import { Button, ButtonVariantType } from './ui/button';

interface DeleteConfirmationDialogProps {
	pending: boolean;
	text: string;
	variant?: ButtonVariantType;
	disabled: boolean;
	formId: string;
	disabledText: string;
	className?: string;
}

const DeleteConfirmationDialog = ({
	pending,
	disabled,
	variant,
	text,
	formId,
	disabledText,
	className
}: DeleteConfirmationDialogProps) => {
	return (
		<AlertDialog>
			<AlertDialogTrigger asChild>
				<Button
					variant={variant}
					disabled={disabled}
					className={cn(
						'w-40 bg-primary text-primary-foreground hover:bg-primary/90 hover:drop-shadow-lg',
						className
					)}
				>
					{text}
				</Button>
			</AlertDialogTrigger>
			<AlertDialogContent className="w-fit bg-card">
				<AlertDialogHeader>
					<AlertDialogTitle>
						Are you absolutely sure?
					</AlertDialogTitle>
					<AlertDialogDescription>
						This action cannot be undone! This item will be
						permanently deleted.
					</AlertDialogDescription>
				</AlertDialogHeader>
				<AlertDialogFooter>
					<AlertDialogCancel asChild>
						<Button variant={'secondary'}>Cancel</Button>
					</AlertDialogCancel>
					<AlertDialogAction asChild>
						<Button
							form={formId}
							disabled={pending || disabled}
							type="submit"
						>
							{pending ? (
								<div className="flex items-center gap-4">
									<p className="text-white">{disabledText}</p>
									<Loader2 className="mr-2 size-4 animate-spin" />
								</div>
							) : (
								text
							)}
						</Button>
					</AlertDialogAction>
				</AlertDialogFooter>
			</AlertDialogContent>
		</AlertDialog>
	);
};

export default DeleteConfirmationDialog;
