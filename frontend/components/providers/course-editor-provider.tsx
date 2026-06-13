'use client';

import { createContext, useRef, useContext } from 'react';

import { useStore } from 'zustand';

import {
	type CourseEditorStore,
	createCourseEditorStore
} from '@/stores/course-editor-store';
import { AccountType } from '@/lib/types/entity-types';

export type CourseEditorStoreApi = ReturnType<typeof createCourseEditorStore>;

export const CourseEditorStoreContext = createContext<
	CourseEditorStoreApi | undefined
>(undefined);

export interface CourseStoreEditorProviderProps {
	initialStudents: AccountType[];
	initialInstructor?: AccountType;
	children: React.ReactNode;
}

export const CourseEditorStoreProvider = ({
	initialStudents,
	initialInstructor,
	children
}: CourseStoreEditorProviderProps) => {
	const storeRef = useRef<CourseEditorStoreApi>();

	if (!storeRef.current) {
		storeRef.current = createCourseEditorStore({
			students: initialStudents,
			instructor: initialInstructor
		});
	}

	return (
		<CourseEditorStoreContext.Provider value={storeRef.current}>
			{children}
		</CourseEditorStoreContext.Provider>
	);
};

export const useCourseEditorStore = <T,>(
	selector: (store: CourseEditorStore) => T
): T => {
	const courseStudentsStoreContext = useContext(CourseEditorStoreContext);

	if (!courseStudentsStoreContext) {
		throw new Error(
			'useCourseEditorStore must be used within CourseEditorStoreProvider'
		);
	}

	return useStore(courseStudentsStoreContext, selector);
};
