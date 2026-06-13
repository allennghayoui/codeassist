import ForgotPasswordEmailForm from '@/components/auth/forgot-password-email-form';

export default function ForgotPasswordPage() {
	return (
		<div className="flex flex-col items-center py-8">
			<h1 className="text-5xl font-bold">Reset Password</h1>
			<ForgotPasswordEmailForm />
		</div>
	);
}
