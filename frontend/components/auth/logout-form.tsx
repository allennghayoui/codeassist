import { logout } from '@/app/(actions)/auth-actions';
import ActionButton from '../action-button';

const LogoutForm = () => {
	return (
		<form
			className="flex flex-col items-center"
			action={async () => {
				'use server';

				await logout();
			}}
			id="logoutForm"
		>
			<ActionButton
				variant={'default'}
				text={'Logout'}
				formId={'logoutForm'}
				disabledText={'Logging out...'}
			/>
		</form>
	);
};

export default LogoutForm;
