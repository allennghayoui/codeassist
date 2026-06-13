import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { fetchSimulatorAIAvailability } from '@/lib/fetch-data/fetch-simulator-ai-availability';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import SimulatorEditor from '@/components/simulator/simulator-editor';
import { defaultFiles } from '@/components/simulator/default-files';
import SimulatorProvider from '@/components/simulator/simulator-provider';

export default async function NewSimulatorPage() {
	const session = await fetchSession();
	const aiAvailable = await fetchSimulatorAIAvailability().catch(() => false);

	return (
		<div className="flex w-full flex-col items-start gap-6 p-8 px-10">
			<div className="flex flex-col gap-2">
				<h1 className="text-3xl font-bold tracking-tight text-foreground">
					New Simulator
				</h1>
				<Breadcrumb>
					<BreadcrumbList className="text-sm text-muted-foreground">
						<BreadcrumbItem>
							<BreadcrumbLink href="/courses">
								Courses
							</BreadcrumbLink>
						</BreadcrumbItem>

						<BreadcrumbSeparator />

						<BreadcrumbItem>
							<BreadcrumbLink href="/simulators">
								Simulators
							</BreadcrumbLink>
						</BreadcrumbItem>

						<BreadcrumbSeparator />

						<BreadcrumbItem>
							<BreadcrumbPage>New Simulator</BreadcrumbPage>
						</BreadcrumbItem>
					</BreadcrumbList>
				</Breadcrumb>
			</div>

			<SimulatorProvider appCode={defaultFiles} autoRun={false}>
				<SimulatorEditor aiAvailable={aiAvailable} />
			</SimulatorProvider>
		</div>
	);
}
