'use client';

import { createContext, useRef, useContext } from 'react';
import { useStore } from 'zustand';
import { type SessionStore, createSessionStore } from '@/stores/session-store';
import { SessionType } from '@/lib/types/auth-types';

export type SessionStoreApi = ReturnType<typeof createSessionStore>;

export const SessionStoreContext = createContext<SessionStoreApi | undefined>(
	undefined
);

export interface CourseStoreEditorProviderProps {
	initialSession?: SessionType;
	children: React.ReactNode;
}

export const SessionStoreProvider = ({
	initialSession,
	children
}: CourseStoreEditorProviderProps) => {
	const storeRef = useRef<SessionStoreApi>();

	if (!storeRef.current) {
		storeRef.current = createSessionStore({
			session: initialSession
		});
	}

	return (
		<SessionStoreContext.Provider value={storeRef.current}>
			{children}
		</SessionStoreContext.Provider>
	);
};

export const useSessionStore = <T,>(
	selector: (store: SessionStore) => T
): T => {
	const sessionStoreContext = useContext(SessionStoreContext);

	if (!sessionStoreContext) {
		throw new Error(
			'useSessionStore must be used within SessionStoreProvider'
		);
	}

	return useStore(sessionStoreContext, selector);
};
