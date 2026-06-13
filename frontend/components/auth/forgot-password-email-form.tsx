'use client';

import { toast } from 'sonner';
import ActionButton from '../action-button';
import { Input } from '../ui/input';
import { forgotPasswordRequest } from '@/app/(actions)/auth-actions';
import { useEffect, useState } from 'react';
import { useCountdown } from '@/hooks/use-countdown';

const ForgotPasswordEmailForm = () => {
	const [isSubmitted, setIsSubmitted] = useState<boolean>(false);
	const { seconds } = useCountdown(60);

	useEffect(() => {
		if (seconds === 0) {
			setIsSubmitted(false);
		}
	}, [seconds]);

	return (
		<>
			{isSubmitted ? (
				<div className="flex flex-col items-center gap-20 py-8">
					<h2 className="text-3xl">
						You will get an email to reset your password shortly.
					</h2>

					<p>You can try again in {seconds} seconds</p>
				</div>
			) : (
				<form
					action={async formData => {
						const result = await forgotPasswordRequest(formData);

						if (result?.error) {
							toast.error(result.error);
							return;
						}

						setIsSubmitted(true);
					}}
					className="flex h-full w-[30rem] translate-y-52 flex-col items-center gap-20"
					id="forgotPasswordForm"
				>
					<div className="flex flex-col gap-10">
						<h2 className="text-xl">
							Please enter you email to for a password reset link
						</h2>

						<div className="flex w-full flex-col items-start gap-2">
							<label>Email</label>
							<Input
								required
								type="email"
								placeholder="john.doe@email.com"
								defaultValue={''}
								name="email"
							/>
						</div>
					</div>

					<ActionButton
						text={'Submit'}
						formId={'forgotPasswordForm'}
						disabledText={'Submitting...'}
					/>
				</form>
			)}
		</>
	);
};

export default ForgotPasswordEmailForm;
