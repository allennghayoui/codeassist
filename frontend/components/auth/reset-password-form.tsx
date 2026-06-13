'use client';

import { Input } from '../ui/input';
import { toast } from 'sonner';

import {
	resetPassword,
	resetForgottenPassword
} from '@/app/(actions)/auth-actions';
import ActionButton from '../action-button';

interface ResetPasswordFormProps {
	token?: string;
}

const ResetPasswordForm = ({ token }: ResetPasswordFormProps) => {
	return (
		<form
			action={async formData => {
				if (
					formData.get('newPassword') !==
					formData.get('confirmNewPassword')
				) {
					toast.error('New passwords do not match');
					return;
				}

				let result;

				if (token) {
					result = await resetForgottenPassword(formData, token);
				} else {
					result = await resetPassword(formData);
				}

				if (result?.error) {
					toast.error(result.error);
					return;
				}
			}}
			id="resetPasswordForm"
			className="flex w-[25rem] flex-col items-center gap-10"
		>
			{!token && (
				<div className="flex w-full flex-col items-start">
					<label className="text-lg font-semibold ">
						Current Password
					</label>
					<Input
						className="bg-white text-lg font-semibold text-foreground"
						required
						type="password"
						name="currentPassword"
						form="resetPasswordForm"
					/>
				</div>
			)}

			<div className="flex w-full flex-col items-start">
				<label className="text-lg font-semibold ">New Password</label>
				<Input
					className="bg-white text-lg font-semibold text-foreground"
					required
					type="password"
					name="newPassword"
					form="resetPasswordForm"
				/>
			</div>

			<div className="flex w-full flex-col items-start">
				<label className="text-lg font-semibold ">
					Confirm New Password
				</label>
				<Input
					className="bg-white text-lg font-semibold text-foreground"
					required
					type="password"
					name="confirmNewPassword"
					form="resetPasswordForm"
				/>
			</div>

			<ActionButton
				text={'Reset Password'}
				formId={'resetPasswordForm'}
				disabledText={'Saving...'}
			/>
		</form>
	);
};

export default ResetPasswordForm;
