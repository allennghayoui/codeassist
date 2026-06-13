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
} from '../ui/alert-dialog';

import { FaRegTrashAlt } from 'react-icons/fa';


const DeleteConversation = () => {
	return (
		<AlertDialog>
			<AlertDialogTrigger
				asChild
				className="absolute bottom-24 right-10"
				title="Delete Conversation"
			>
				<span className="hover:scale-125">
					<FaRegTrashAlt className="w-6 text-white hover:cursor-pointer" />
				</span>
			</AlertDialogTrigger>
			<AlertDialogContent className="w-fit bg-card text-card-foreground">
				<AlertDialogHeader>
					<AlertDialogTitle>
						Are you sure you want to delete the conversation?
					</AlertDialogTitle>
					<AlertDialogDescription>
						This action will permanently delete the current
						conversation with the chatbot and cannot be undone.
					</AlertDialogDescription>
				</AlertDialogHeader>
				<AlertDialogFooter>
					<AlertDialogCancel className="bg-white text-foreground hover:bg-accent hover:text-accent-foreground">
						Cancel
					</AlertDialogCancel>
					<AlertDialogAction
						form="deleteChatbotConversationForm"
						className="bg-red-900 hover:bg-primary/90"
						type="submit"
					>
						Delete
					</AlertDialogAction>
				</AlertDialogFooter>
			</AlertDialogContent>
		</AlertDialog>
	);
};

export default DeleteConversation;
