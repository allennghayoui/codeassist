export default function NotFound() {
	return (
		<div className="mx-auto flex size-[35rem] flex-col items-center text-foreground">
			<div className="flex translate-y-40 flex-col items-center">
				<h1 className="text-6xl font-bold">404: NOT FOUND</h1>
				<h3 className="text-2xl font-semibold">
					The page you requested was not found.
				</h3>
			</div>
		</div>
	);
}
