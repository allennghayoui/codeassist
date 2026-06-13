'use client';

import { createContext, useRef, useContext } from 'react';

import { useStore } from 'zustand';

import {
	type AccountEditorStore,
	createAccountEditorStore
} from '@/stores/account-editor-store';
import { AccountType } from '@/lib/types/entity-types';

export type AccountEditorStoreApi = ReturnType<typeof createAccountEditorStore>;

export const AccountEditorStoreContext = createContext<
	AccountEditorStoreApi | undefined
>(undefined);

export interface AccountEditorStoreProviderProps {
	initialAccounts: AccountType[];
	children: React.ReactNode;
}

export const AccountEditorStoreProvider = ({
	initialAccounts,
	children
}: AccountEditorStoreProviderProps) => {
	const storeRef = useRef<AccountEditorStoreApi>();

	if (!storeRef.current) {
		storeRef.current = createAccountEditorStore({
			accounts: initialAccounts
		});
	}

	return (
		<AccountEditorStoreContext.Provider value={storeRef.current}>
			{children}
		</AccountEditorStoreContext.Provider>
	);
};

export const useAccountEditorStore = <T,>(
	selector: (store: AccountEditorStore) => T
): T => {
	const accountsStoreContext = useContext(AccountEditorStoreContext);

	if (!accountsStoreContext) {
		throw new Error(
			'useAccountEditorStore must be used within AccountEditorStoreProvider'
		);
	}

	return useStore(accountsStoreContext, selector);
};
