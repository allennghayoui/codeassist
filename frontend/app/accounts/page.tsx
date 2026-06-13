import AccountsDataTable from '@/components/account/accounts-data-table/accounts-data-table';
import { columns } from '@/components/account/accounts-data-table/accounts-columns';
import MainNavbar from '@/components/main-navbar/main-navbar';
import { SessionStoreProvider } from '@/components/providers/session-provider';
import { UnauthorizedError } from '@/lib/exceptions';
import { fetchAccountsByInstitution } from '@/lib/fetch-data/fetch-account';
import { fetchInstitutionRoles } from '@/lib/fetch-data/fetch-role';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { checkPermission } from '@/lib/utils';
import { redirect, RedirectType } from 'next/navigation';
import { Suspense } from 'react';

interface AccountsPageProps {
	searchParams: {
		page: number;
		sortId: string;
		sortDir: string;
		name?: string;
		role?: string;
	};
}

export default async function AccountsPage({
	searchParams
}: AccountsPageProps) {
	const session = await fetchSession();

	const hasAccessAllAccountEditorPermissions = checkPermission(
		'MANAGE_USERS',
		session.role.permissions
	);

	if (!hasAccessAllAccountEditorPermissions) throw new UnauthorizedError();

	const { page, sortId, sortDir, name, role } = searchParams;

	if (!page || !sortId || !sortDir) {
		redirect(
			`?page=1&sortId=NAME&sortDir=ASC${name ? `&name=${name}` : ''}${role ? `&role=${role}` : ''}`,
			RedirectType.replace
		);
	}

	const roles = await fetchInstitutionRoles();

	const { accounts, pageNumbers } = await fetchAccountsByInstitution(
		page,
		sortId,
		sortDir,
		name,
		role
	);

	return (
		<SessionStoreProvider initialSession={session}>
			<div className="flex h-full text-foreground">
				<MainNavbar />
				<div className="flex w-full flex-col gap-10 px-20 py-10">
					<div className="h-20 border-b-2">
						<h1 className="text-4xl font-bold">Accounts</h1>
					</div>

					<div>
						<Suspense fallback={'Loading...'}>
							<AccountsDataTable
								columns={columns}
								data={accounts}
								pageNumbers={pageNumbers}
								roles={roles}
							/>
						</Suspense>
					</div>
				</div>
			</div>
		</SessionStoreProvider>
	);
}
