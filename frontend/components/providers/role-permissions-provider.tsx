'use client';

import { createContext, useRef, useContext } from 'react';

import { useStore } from 'zustand';

import {
	type RolePermissionsStore,
	createRolePermissionsStore
} from '@/stores/role-permissions-store';

export type RolePermissionsStoreApi = ReturnType<
	typeof createRolePermissionsStore
>;

export const RolePermissionsStoreContext = createContext<
	RolePermissionsStoreApi | undefined
>(undefined);

export interface RolePermissionsStoreProviderProps {
	children: React.ReactNode;
}

export const RolePermissionsStoreProvider = ({
	children
}: RolePermissionsStoreProviderProps) => {
	const storeRef = useRef<RolePermissionsStoreApi>();

	if (!storeRef.current) {
		storeRef.current = createRolePermissionsStore();
	}

	return (
		<RolePermissionsStoreContext.Provider value={storeRef.current}>
			{children}
		</RolePermissionsStoreContext.Provider>
	);
};

export const useRolePermissionsStore = <T,>(
	selector: (store: RolePermissionsStore) => T
): T => {
	const rolePermissionsStoreContext = useContext(RolePermissionsStoreContext);

	if (!rolePermissionsStoreContext) {
		throw new Error(
			'useRolePermissionsStore must be used within RolePermissionsStoreProvider'
		);
	}

	return useStore(rolePermissionsStoreContext, selector);
};
