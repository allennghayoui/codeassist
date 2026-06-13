'use client';

import { SessionType } from '@/lib/types/auth-types';
import { checkPermission, cn } from '@/lib/utils';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import {
	BookOpen,
	Users,
	Bot,
	Sparkles,
	UserRound,
	type LucideIcon
} from 'lucide-react';

interface MainNavbarItemsProps {
	session: SessionType;
}

const MainNavbarItems = ({ session }: MainNavbarItemsProps) => {
	const navbarItems: {
		id: number;
		name: string;
		link: string;
		icon: LucideIcon;
		requiresAccessAllPermissions: boolean;
		hasAccessAllPermission?: boolean;
	}[] = [
		{
			id: 1,
			name: 'Courses',
			link: '/courses',
			icon: BookOpen,
			requiresAccessAllPermissions: false
		},
		{
			id: 2,
			name: 'Accounts',
			link: '/accounts',
			icon: Users,
			requiresAccessAllPermissions: true,
			hasAccessAllPermission: checkPermission(
				'MANAGE_USERS',
				session.role.permissions
			)
		},
		{
			id: 3,
			name: 'Simulators',
			link: '/simulators',
			icon: Bot,
			requiresAccessAllPermissions: true,
			hasAccessAllPermission: checkPermission(
				'AUTHOR_SIMULATOR',
				session.role.permissions
			)
		},
		{
			id: 4,
			name: 'AI Tutor',
			link: '/accounts/ai-tutor',
			icon: Sparkles,
			requiresAccessAllPermissions: true,
			hasAccessAllPermission: checkPermission(
				'CONFIGURE_AI_TUTOR',
				session.role.permissions
			)
		},
		{
			id: 5,
			name: 'Profile',
			link: '/profile',
			icon: UserRound,
			requiresAccessAllPermissions: false
		}
	];

	const currentPathName = usePathname();

	return (
		<ul className="flex flex-1 flex-col gap-1">
			{navbarItems.map(item => {
				const showItem =
					!item.requiresAccessAllPermissions ||
					(item.requiresAccessAllPermissions &&
						item.hasAccessAllPermission);

				if (!showItem) return null;

				const isActive = currentPathName === item.link;
				const Icon = item.icon;

				return (
					<li key={item.id}>
						<Link
							href={item.link}
							className={cn(
								'flex h-11 items-center gap-3 rounded-md px-3 text-sm font-medium transition-colors',
								isActive
									? 'bg-primary text-primary-foreground shadow-sm'
									: 'text-slate-300 hover:bg-white/5 hover:text-white'
							)}
						>
							<Icon className="size-5 shrink-0" />
							{item.name}
						</Link>
					</li>
				);
			})}
		</ul>
	);
};

export default MainNavbarItems;
