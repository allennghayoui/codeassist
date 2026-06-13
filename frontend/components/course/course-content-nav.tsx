'use client';

import { useEffect, useRef, useState } from 'react';

import { Button } from '../ui/button';
import { cn } from '@/lib/utils';

interface CourseContentNavProps {
	children: React.ReactNode;
}

const CourseContentNav = ({ children }: CourseContentNavProps) => {
	const navRef = useRef<HTMLDivElement | null>(null);
	const [isNavOpen, setIsNavOpen] = useState(false);

	const handleClickOutside = (event: MouseEvent) => {
		if (navRef.current && !navRef.current.contains(event.target as Node)) {
			setIsNavOpen(false);
		}
	};

	useEffect(() => {
		document.addEventListener('click', handleClickOutside);

		return () => {
			document.removeEventListener('click', handleClickOutside);
		};
	}, []);

	return (
		<div
			className={isNavOpen ? 'fixed z-10 h-full' : 'fixed z-10 w-0'}
			ref={navRef}
		>
			{isNavOpen && children}
			<Button
				className={cn(
					'absolute top-20 -translate-x-12 -rotate-90 bg-primary text-primary-foreground hover:bg-primary/90',
					{
						'absolute top-20 -z-10 translate-x-[17rem] -rotate-90 bg-primary text-primary-foreground hover:bg-primary/90':
							isNavOpen
					}
				)}
				onClick={() => setIsNavOpen(!isNavOpen)}
			>
				Course Content
			</Button>
		</div>
	);
};

export default CourseContentNav;
