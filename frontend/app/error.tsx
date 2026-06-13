'use client';

interface ErrorPageProps {
	error: Error;
}

export default function ErrorPage({ error }: ErrorPageProps) {
	return (
		<div className="mx-auto flex h-[35rem] w-[50rem] flex-col items-center text-foreground">
			<div className="flex translate-y-40 flex-col items-center">
				<h1 className="text-6xl font-bold">{error.name}</h1>
				<h3 className="text-2xl font-semibold">{error.message}</h3>
			</div>
		</div>
	);
}
