import { AccountType } from '@/lib/types/entity-types';
import { createStore } from 'zustand';

export type CourseEditorState = {
    students: AccountType[];
    instructor?: AccountType;
}

export type CourseEditorActions = {
    removeStudent: (email: string) => void;
    addStudent: (student: AccountType) => void;
    addInstructor: (instructor: AccountType) => void;
    removeInstructor: () => void;
}

export type CourseEditorStore = CourseEditorState & CourseEditorActions;

export const defaultInitialState: CourseEditorState = {
    students: [] as AccountType[],
    instructor: undefined
}

export const createCourseEditorStore = (
    initState: CourseEditorState = defaultInitialState,
) => {
    return createStore<CourseEditorStore>()((set) => ({
        ...initState,
        removeStudent: (email) => set((state) => ({ students: state.students.filter((student) => student.email !== email)})),
        addStudent: (student) => set((state) => ({ students: [...state.students, student ]})),
        addInstructor: (instructor) => set((state) => ({ instructor: instructor})),
        removeInstructor: () => set((state) => ({ instructor: undefined})),
    }))
}