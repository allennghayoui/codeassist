import ProfileInformationEditor from '@/components/profile/profile-editor';
import MainNavbar from '@/components/main-navbar/main-navbar';
import { Avatar, AvatarFallback, AvatarImage } from '@/components/ui/avatar';
import { fetchProfile } from '@/lib/fetch-data/fetch-account';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import type { AccountType } from '@/lib/types/entity-types';
import { checkPermission, formatFullName, getNameInitials } from '@/lib/utils';
import { SessionStoreProvider } from '@/components/providers/session-provider';
import Link from 'next/link';
import { Button } from '@/components/ui/button';

export default async function ProfilePage() {
	const session = await fetchSession();

	const accountProfile: AccountType = await fetchProfile();

	const hasManageUsersPermission = await checkPermission(
		'MANAGE_USERS',
		accountProfile.role.permissions
	);

	return (
		<SessionStoreProvider initialSession={session}>
			<div className="flex h-full text-foreground">
				<MainNavbar />
				<div className="flex w-full flex-col items-center gap-10 px-20 py-10">
					<div className="flex w-full flex-col items-center gap-4">
						<Avatar className="size-48">
							<AvatarFallback className="text-5xl text-foreground">
								{getNameInitials(
									accountProfile.firstName,
									accountProfile.lastName
								)}
							</AvatarFallback>
							<AvatarImage
								src={accountProfile.profilePictureUri}
							/>
						</Avatar>

						<h1 className="text-5xl font-black text-foreground">
							{formatFullName(
								accountProfile.firstName,
								accountProfile.lastName
							)}
						</h1>
					</div>

					<div className="flex size-full flex-col items-center justify-between gap-4 py-10 2xl:px-20">
						<hr className="mx-auto h-px w-1/4 bg-border" />
						<div className="flex w-full items-center justify-between py-2 text-lg font-semibold text-foreground">
							<p>Full Name</p>
							<p>
								{formatFullName(
									accountProfile.firstName,
									accountProfile.lastName
								)}
							</p>
						</div>
						<div className="flex w-full items-center justify-between py-2 text-lg font-semibold text-foreground">
							<p>Email</p>
							<p>{accountProfile.email}</p>
						</div>
						<div className="flex w-full items-center justify-between py-2 text-lg font-semibold text-foreground">
							<p>Date of Birth</p>{' '}
							<p>{accountProfile.dateOfBirth}</p>
						</div>
						<div className="flex w-full items-center justify-between text-wrap py-2 text-lg font-semibold text-foreground">
							<p>Institution</p>
							<p>{accountProfile.institution.name}</p>
						</div>
						<div className="flex w-full items-center justify-between py-2 text-lg font-semibold text-foreground">
							<p>Role</p>
							<p>{accountProfile.role.name}</p>
						</div>
						<div className="flex w-full items-center justify-between py-2 text-lg font-semibold text-foreground">
							<p>Education</p>
							<p>{accountProfile.educationLevel.name}</p>
						</div>
						<Button className="w-40" asChild>
							<Link href={'/reset-password'}>Reset Password</Link>
						</Button>
					</div>
				</div>
			</div>
		</SessionStoreProvider>
	);
}
