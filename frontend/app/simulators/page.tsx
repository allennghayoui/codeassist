import { fetchSession } from '@/lib/fetch-data/fetch-session';
import { fetchSimulators } from '@/lib/fetch-data/fetch-simulator';
import { SimulatorType } from '@/lib/types/entity-types';
import Link from 'next/link';
import MainNavbar from '@/components/main-navbar/main-navbar';
import { SessionStoreProvider } from '@/components/providers/session-provider';
import { Button } from '@/components/ui/button';
import { Bot, Plus } from 'lucide-react';

export default async function SimulatorListPage() {
	const session = await fetchSession();

	const simulators: SimulatorType[] = await fetchSimulators();

	return (
		<SessionStoreProvider initialSession={session}>
			<div className="flex h-full text-foreground">
				<MainNavbar />
				<div className="flex w-full flex-col gap-8 px-20 py-10">
					<div className="flex items-center justify-between border-b border-border pb-5">
						<div className="flex flex-col gap-1">
							<h1 className="text-3xl font-bold tracking-tight text-foreground">
								Simulators
							</h1>
							<p className="text-sm text-muted-foreground">
								Animations that visualise a student&apos;s
								solution.
							</p>
						</div>
						<Button asChild>
							<Link href={`/simulators/new`}>
								<Plus className="size-4" />
								New Simulator
							</Link>
						</Button>
					</div>

					{simulators.length === 0 ? (
						<div className="flex flex-col items-center justify-center gap-2 rounded-lg border border-dashed border-border py-20 text-center">
							<Bot className="size-8 text-muted-foreground" />
							<p className="font-medium text-foreground">
								No simulators yet
							</p>
							<p className="text-sm text-muted-foreground">
								Create one to attach an animation to an
								exercise.
							</p>
						</div>
					) : (
						<div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
							{simulators.map(simulator => (
								<Link
									key={simulator.simulatorId}
									href={`/simulators/${simulator.simulatorId}`}
									className="group flex flex-col gap-3 rounded-lg border border-border bg-card p-6 shadow-sm transition-all hover:-translate-y-0.5 hover:border-primary/50 hover:shadow-md"
								>
									<span className="flex size-10 items-center justify-center rounded-md bg-primary/10 text-primary">
										<Bot className="size-5" />
									</span>
									<span className="text-lg font-semibold text-foreground">
										{simulator.name}
									</span>
								</Link>
							))}
						</div>
					)}
				</div>
			</div>
		</SessionStoreProvider>
	);
}
