import { AccountType } from '@/lib/types/entity-types';
import { createStore } from 'zustand';

export type AccountEditorState = {
    accounts: AccountType[];
}

export type AccountEditorActions = {
    removeStudent: (email: string) => void;
    addStudent: (account: AccountType) => void;
    addStudentsBatch: (accounts: AccountType[]) => void;
}

export type AccountEditorStore = AccountEditorState & AccountEditorActions;

export const defaultInitialState: AccountEditorState = {
    accounts: [] as AccountType[]
}

export const createAccountEditorStore = (
    initState: AccountEditorState = defaultInitialState,
) => {
    return createStore<AccountEditorStore>()((set) => ({
        ...initState,
        removeStudent: (email) => set((state) => ({ accounts: state.accounts.filter((account) => account.email !== email)})),
        addStudent: (account) => set((state) => ({ accounts: [...state.accounts, account ]})),
        addStudentsBatch: (accounts) => set((state) => ({ accounts: [...state.accounts, ...accounts] }))
    }))
}