import { fetchResources } from '@/lib/fetch-data/fetch-resource';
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
import { Suspense } from 'react';
import RoleTable from '@/components/role/role-table';
import { RolePermissionsStoreProvider } from '@/components/providers/role-permissions-provider';

export default async function RolesPage() {
	const session = await fetchSession();

	const roles = await fetchInstitutionRoles();
	const resources = await fetchResources();

	return (
		<div className="flex flex-col items-center gap-10 px-20 py-8">
			<h1 className="text-5xl font-bold text-foreground">Roles</h1>
			<div className="flex w-[40rem] flex-col gap-8">
				<Breadcrumb className="flex w-full items-start">
					<BreadcrumbList className="text-lg text-foreground">
						<BreadcrumbItem>
							<BreadcrumbLink href="/accounts">
								Accounts
							</BreadcrumbLink>
						</BreadcrumbItem>

						<BreadcrumbSeparator />

						<BreadcrumbItem>
							<BreadcrumbPage>Roles</BreadcrumbPage>
						</BreadcrumbItem>
					</BreadcrumbList>
				</Breadcrumb>

				<Suspense fallback={'Loading...'}>
					<RolePermissionsStoreProvider>
						<RoleTable roles={roles} resources={resources} />
					</RolePermissionsStoreProvider>
				</Suspense>
			</div>
		</div>
	);
}
