import NewAccountEditor from '@/components/account/new-account-editor';
import { AccountEditorStoreProvider } from '@/components/providers/account-editor-provider';
import { SessionStoreProvider } from '@/components/providers/session-provider';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import { fetchEducationLevels } from '@/lib/fetch-data/fetch-education-level';
import { fetchInstitutionRoles } from '@/lib/fetch-data/fetch-role';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { Suspense } from 'react';

export default async function NewAccountPage() {
	const session = await fetchSession();

	const educationLevels = await fetchEducationLevels();
	const roles = await fetchInstitutionRoles();

	return (
		<SessionStoreProvider initialSession={session}>
			<div className="flex flex-col items-center gap-10 px-20 py-8">
				<h1 className="text-5xl font-bold text-foreground">
					New Account Editor
				</h1>
				<div className="flex flex-col gap-2">
					<Breadcrumb className="flex w-full items-start">
						<BreadcrumbList className="text-lg text-foreground">
							<BreadcrumbItem>
								<BreadcrumbLink href="/accounts">
									Accounts
								</BreadcrumbLink>
							</BreadcrumbItem>

							<BreadcrumbSeparator />

							<BreadcrumbItem>
								<BreadcrumbPage>New Account</BreadcrumbPage>
							</BreadcrumbItem>
						</BreadcrumbList>
					</Breadcrumb>

					<AccountEditorStoreProvider initialAccounts={[]}>
						<Suspense fallback={'Loading...'}>
							<NewAccountEditor
								roles={roles}
								educationLevels={educationLevels}
							/>
						</Suspense>
					</AccountEditorStoreProvider>
				</div>
			</div>
		</SessionStoreProvider>
	);
}
