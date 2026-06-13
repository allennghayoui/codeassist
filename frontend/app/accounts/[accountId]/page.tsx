import AccountEditor from '@/components/account/account-editor';
import { SessionStoreProvider } from '@/components/providers/session-provider';
import { fetchEducationLevels } from '@/lib/fetch-data/fetch-education-level';
import { fetchInstitutionRoles } from '@/lib/fetch-data/fetch-role';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import { fetchAccountById } from '@/lib/fetch-data/fetch-account';
import ActionButton from '@/components/action-button';
import { Toaster } from 'sonner';
import { Suspense } from 'react';
import { formatFullName } from '@/lib/utils';

interface AccountPageProps {
	params: {
		accountId: number;
	};
}

export default async function AccountPage({ params }: AccountPageProps) {
	const session = await fetchSession();

	const educationLevels = await fetchEducationLevels();
	const roles = await fetchInstitutionRoles();

	const account = await fetchAccountById(params.accountId);

	return (
		<div className="flex flex-col items-center gap-20 px-20 py-8">
			<h1 className="text-5xl font-bold text-foreground">Account Editor</h1>

			<div className="flex w-[45rem] flex-col items-center gap-10">
				<Breadcrumb className="flex w-full items-start">
					<BreadcrumbList className="text-lg text-foreground">
						<BreadcrumbItem>
							<BreadcrumbLink href="/accounts">
								Accounts
							</BreadcrumbLink>
						</BreadcrumbItem>

						<BreadcrumbSeparator />

						<BreadcrumbItem>
							<BreadcrumbPage>
								{formatFullName(
									account.firstName,
									account.lastName
								)}
							</BreadcrumbPage>
						</BreadcrumbItem>
					</BreadcrumbList>
				</Breadcrumb>

				<Suspense fallback="Loading...">
					<AccountEditor
						roles={roles}
						account={account}
						educationLevels={educationLevels}
					/>
				</Suspense>

				<ActionButton
					text={'Save'}
					disabledText={'Saving...'}
					formId={'saveAccountForm'}
				/>
			</div>
		</div>
	);
}
