import { GeistSans } from 'geist/font/sans';
import { GeistMono } from 'geist/font/mono';

import '@/app/globals.css';
import { cn } from '@/lib/utils';

// UPLOADTHING
import { NextSSRPlugin } from '@uploadthing/react/next-ssr-plugin';
import { extractRouterConfig } from 'uploadthing/server';

import { utFileRouter } from './api/uploadthing/core';
import { Toaster } from 'sonner';
import Providers from '@/components/providers';

import moment from 'moment-timezone';

export const metadata = {
	metadataBase: new URL(
		process.env.NEXT_PUBLIC_SITE_URL ?? 'http://localhost:3000'
	),
	alternates: {
		canonical: '/',
		languages: {
			'en-US': '/en-US'
		}
	}
};

interface RootLayoutProps {
	children: React.ReactNode;
}

export default function RootLayout({ children }: RootLayoutProps) {
	moment.tz.setDefault(moment.tz.guess(true));
	return (
		<html lang="en" suppressHydrationWarning={true}>
			<body
				suppressHydrationWarning={true}
				className={cn(
					'flex flex-col items-center bg-background font-sans text-foreground antialiased',
					GeistSans.variable,
					GeistMono.variable
				)}
			>
				<div className="flex size-full flex-col items-center justify-center gap-2 py-20 md:hidden">
					<h1 className="text-4xl font-black text-foreground">
						Screen Too Small
					</h1>
					<h3 className="text-lg font-medium text-muted-foreground">
						Please visit this page from a device with a larger
						screen.
					</h3>
				</div>

				<main className="relative hidden size-full md:flex md:flex-col">
					<Providers>
						<NextSSRPlugin
							routerConfig={extractRouterConfig(utFileRouter)}
						/>
						{children}
						<Toaster
							richColors
							closeButton
							position="bottom-left"
						/>
					</Providers>
				</main>
			</body>
		</html>
	);
}
