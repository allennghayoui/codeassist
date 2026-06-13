import { redirect } from 'next/navigation';
import { Suspense } from 'react';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { fetchInstitutionAIConfig } from '@/lib/fetch-data/fetch-institution-ai-config';
import { checkPermission } from '@/lib/utils';
import InstitutionAIConfigForm from '@/components/institution-ai-config/institution-ai-config-form';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';

export default async function AITutorConfigPage() {
	const session = await fetchSession();

	if (!checkPermission('CONFIGURE_AI_TUTOR', session.role.permissions)) {
		redirect('/courses');
	}

	const aiConfig = await fetchInstitutionAIConfig();

	return (
		<div className="flex flex-col items-center gap-10 px-20 py-8">
			<h1 className="text-5xl font-bold text-foreground">AI Tutor</h1>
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
							<BreadcrumbPage>AI Tutor</BreadcrumbPage>
						</BreadcrumbItem>
					</BreadcrumbList>
				</Breadcrumb>

				<p className="text-muted-foreground">
					Configure the AI provider used by the tutor for your
					institution. Students get hints from this provider; if it is
					not set up, the tutor is unavailable for them.
				</p>

				<Suspense fallback={'Loading...'}>
					<InstitutionAIConfigForm aiConfig={aiConfig} />
				</Suspense>
			</div>
		</div>
	);
}
