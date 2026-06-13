import { Inconsolata } from 'next/font/google';
import { Button } from './ui/button';
import { useExerciseSolutionStore } from './providers/exercise-solution-provider';

const inconsolata = Inconsolata({ subsets: ['latin'] });

interface OutputConsoleProps {
	isOutputOpen: boolean;
	setIsOutputOpen: (isOutputOpen: boolean) => void;
}

const OUTCOME_LABELS: Record<string, string> = {
	PASSED: 'All tests passed!',
	FAILED: 'Some tests failed',
	ERROR: 'Your code could not run',
	TIMEOUT: 'Time limit exceeded',
	MEMORY_EXCEEDED: 'Memory limit exceeded',
	OUTPUT_LIMIT: 'Output limit exceeded'
};

const OutputConsole = ({
	isOutputOpen,
	setIsOutputOpen
}: OutputConsoleProps) => {
	const { codeResult } = useExerciseSolutionStore(state => state);

	const outcome = codeResult?.outcome ?? '';
	const passed = outcome === 'PASSED';
	const summary = codeResult?.summary;
	const failures = codeResult?.failures ?? [];

	return (
		<div className="absolute bottom-0 w-full">
			<Button
				className="rounded-none bg-secondary text-secondary-foreground hover:bg-secondary/80"
				type="button"
				onClick={() => setIsOutputOpen(!isOutputOpen)}
			>
				Output
			</Button>
			{isOutputOpen && (
				<div
					className={`${inconsolata.className} h-60 w-full overflow-y-auto whitespace-pre-wrap bg-card px-6 py-2 text-sm text-foreground`}
					id="output-console"
				>
					{outcome && (
						<div className="flex flex-col gap-3">
							<h3
								className={
									passed ? 'text-green-600' : 'text-red-600'
								}
							>
								{OUTCOME_LABELS[outcome] ?? outcome}
								{summary &&
									summary.total > 0 &&
									` (${summary.passed}/${summary.total} passed)`}
							</h3>

							{failures.map((failure, index) => (
								<div key={index} className="text-red-600">
									<p className="font-bold">{failure.test}</p>
									<pre className="whitespace-pre-wrap">
										{failure.message}
									</pre>
								</div>
							))}

							{codeResult?.stdout && (
								<div>
									<p className="text-muted-foreground">
										Output:
									</p>
									<p className="text-foreground">
										{codeResult.stdout}
									</p>
								</div>
							)}
						</div>
					)}
				</div>
			)}
		</div>
	);
};

export default OutputConsole;
