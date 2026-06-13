'use client';

import { login } from '@/app/(actions)/auth-actions';
import { toast } from 'sonner';
import ActionButton from '../action-button';
import Link from 'next/link';

interface LoginFormProps {
	children: React.ReactNode;
}

const LoginForm = ({ children }: LoginFormProps) => {
	return (
		<form
			className="flex w-[26rem] max-w-[90vw] flex-col items-center gap-6 rounded-xl border border-border bg-card p-10 shadow-lg"
			action={async formData => {
				const result = await login(formData);

				if (result?.error) {
					toast.error(result.error);
				}
			}}
			id="loginForm"
		>
			{children}
			<ActionButton
				variant={'default'}
				text={'Login'}
				formId={'loginForm'}
				disabledText={'Logging in...'}
				className="w-full"
			/>

			<Link
				className="text-sm text-muted-foreground transition-colors hover:text-foreground"
				href={'/forgot-password'}
			>
				Forgot password?
			</Link>
		</form>
	);
};

export default LoginForm;
