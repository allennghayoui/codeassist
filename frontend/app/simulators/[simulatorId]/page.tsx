import NotFound from '@/app/not-found';
import SimulatorEditor from '@/components/simulator/simulator-editor';
import SimulatorProvider from '@/components/simulator/simulator-provider';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator
} from '@/components/ui/breadcrumb';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { fetchSimulator } from '@/lib/fetch-data/fetch-simulator';
import { fetchSimulatorAIAvailability } from '@/lib/fetch-data/fetch-simulator-ai-availability';

interface SimulatorPageProps {
	params: {
		simulatorId: number;
	};
}

export default async function SimulatorPage({ params }: SimulatorPageProps) {
	const session = await fetchSession();
	const aiAvailable = await fetchSimulatorAIAvailability().catch(() => false);

	const { simulatorId } = params;

	const simulator = await fetchSimulator(simulatorId);

	if (!simulator) {
		return <NotFound />;
	}

	return (
		<div className="flex h-full w-full flex-col items-start gap-6 p-8">
			<div className="flex flex-col gap-2">
				<h1 className="text-3xl font-bold tracking-tight text-foreground">
					Simulator Editor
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
							<BreadcrumbPage>{simulator.name}</BreadcrumbPage>
						</BreadcrumbItem>
					</BreadcrumbList>
				</Breadcrumb>
			</div>

			<SimulatorProvider appCode={simulator.appCode}>
				<SimulatorEditor
					simulator={simulator}
					aiAvailable={aiAvailable}
				/>
			</SimulatorProvider>
		</div>
	);
}
