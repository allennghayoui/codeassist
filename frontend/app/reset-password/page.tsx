import ResetPasswordForm from '@/components/auth/reset-password-form';
import { getSessionCookie } from '@/lib/auth-utils';
import { UnauthorizedError } from '@/lib/exceptions';

interface ResetPasswordPageProps {
	searchParams: {
		token: string;
	};
}

export default async function ResetPasswordPage({
	searchParams
}: ResetPasswordPageProps) {
	if (!searchParams || !searchParams.token) {
		const sessionCookie = getSessionCookie();
		if (!sessionCookie) throw new UnauthorizedError();
	}

	return (
		<div className="flex flex-col items-center gap-20 py-8">
			<h1 className="text-5xl font-bold">Reset Password</h1>
			<ResetPasswordForm
				token={searchParams ? searchParams.token : undefined}
			/>
		</div>
	);
}
