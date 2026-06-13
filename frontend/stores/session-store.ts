import { SessionType } from '@/lib/types/auth-types';
import { createStore } from 'zustand';

export type SessionState = {
	session?: SessionType;
};


export type SessionStore = SessionState;

export const defaultInitialState: SessionState = {
	session: undefined
};

export const createSessionStore = (
	initState: SessionState = defaultInitialState
) => {
	return createStore<SessionStore>()(set => ({
		...initState
	}));
};
