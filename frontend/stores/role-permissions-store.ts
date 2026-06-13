import { PermissionType } from '@/lib/types/entity-types';
import { createStore } from 'zustand';

export type RolePermissionsState = {
    rolePermissions: PermissionType[];
}

export type RolePermissionsActions = {
    setPermissions: (permissions: PermissionType[]) => void;
    addPermission: (permission: PermissionType) => void;
    removePermission: (permissionName: string) => void;
}

export type RolePermissionsStore = RolePermissionsState & RolePermissionsActions;

export const defaultInitialState: RolePermissionsState = {
    rolePermissions: [] as PermissionType[]
}

export const createRolePermissionsStore = (
    initState: RolePermissionsState = defaultInitialState,
) => {
    return createStore<RolePermissionsStore>()((set) => ({
        ...initState,
        setPermissions: (permissions) => set(() => ({ rolePermissions: permissions })),
        addPermission: (permission) => set((state) => ({ rolePermissions: [...state.rolePermissions, permission] })),
        removePermission: (permissionName) => set((state) => ({ rolePermissions: state.rolePermissions.filter((permission) => permission.name !== permissionName) })),
    }))
}
