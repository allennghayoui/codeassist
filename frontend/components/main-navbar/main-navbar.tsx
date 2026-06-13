import { formatFullName, getNameInitials } from '@/lib/utils';
import { Avatar, AvatarImage, AvatarFallback } from '../ui/avatar';
import MainNavbarItems from './main-navbar-items';
import { fetchSession } from '@/lib/fetch-data/fetch-session';
import LogoutForm from '../auth/logout-form';

const MainNavbar = async () => {
	const session = await fetchSession();

	return (
		<nav className="flex h-full w-72 shrink-0 flex-col gap-6 border-r border-slate-800 bg-slate-900 px-4 py-8 text-slate-100">
			<div className="px-2">
				<span className="text-xl font-bold tracking-tight text-white">
					Code<span className="text-primary">Assist</span>
				</span>
			</div>

			<div className="flex items-center gap-3 rounded-lg bg-white/5 p-3">
				<Avatar className="size-11 shrink-0">
					<AvatarImage
						src={session.profilePictureUri}
						alt={`@${getNameInitials(
							session.firstName,
							session.lastName
						)}`}
					/>
					<AvatarFallback className="bg-primary text-sm font-semibold text-primary-foreground">
						{getNameInitials(session.firstName, session.lastName)}
					</AvatarFallback>
				</Avatar>
				<div className="min-w-0">
					<p className="truncate text-sm font-semibold text-white">
						{formatFullName(session.firstName, session.lastName)}
					</p>
					<p className="truncate text-xs text-slate-400">
						{session.email}
					</p>
				</div>
			</div>

			<div className="flex items-center justify-between px-2 text-xs text-slate-400">
				<span className="rounded-full bg-primary/15 px-2 py-0.5 font-medium text-primary">
					{session.role.name}
				</span>
				<span className="truncate pl-2">{session.institution.name}</span>
			</div>

			<MainNavbarItems session={session} />

			<LogoutForm />
		</nav>
	);
};

export default MainNavbar;
