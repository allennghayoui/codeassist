import LoginForm from '@/components/auth/login-form';
import { Input } from '@/components/ui/input';

export default async function LoginPage() {
	return (
		<div className="flex size-full flex-col items-center justify-center gap-8 px-4">
			<div className="flex flex-col items-center gap-1">
				<span className="text-3xl font-bold tracking-tight text-foreground">
					Code<span className="text-primary">Assist</span>
				</span>
				<p className="text-sm text-muted-foreground">
					Sign in to your account
				</p>
			</div>

			<LoginForm>
				<div className="flex w-full flex-col items-start gap-2">
					<label className="text-sm font-medium text-foreground">
						Email
					</label>
					<Input
						required
						name="email"
						type="email"
						placeholder="john.doe@email.com"
					/>
				</div>

				<div className="flex w-full flex-col items-start gap-2">
					<label className="text-sm font-medium text-foreground">
						Password
					</label>
					<Input
						required
						name="password"
						type="password"
						placeholder="Password"
					/>
				</div>
			</LoginForm>
		</div>
	);
}
