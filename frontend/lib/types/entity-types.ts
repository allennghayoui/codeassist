import { SandpackFiles } from '@codesandbox/sandpack-react';

type ObjectValues<T> = T[keyof T];

export const PROGRAMMING_LANGUAGE_ENUM = {
	PYTHON: 'PYTHON',
	JAVA: 'JAVA',
	JAVASCRIPT: 'JAVASCRIPT',
	TYPESCRIPT: 'TYPESCRIPT'
} as const;

export type ProgrammingLanguageType = ObjectValues<
	typeof PROGRAMMING_LANGUAGE_ENUM
>;

export type ExerciseType = {
	exerciseId?: number;
	title: string;
	programmingLanguage: ProgrammingLanguageType;
	exerciseGiven?: string;
	starterCode?: StarterCodeType;
	unitTests?: string;
	proposedSolution?: string;
	maxGrade: number;
	createdAt: string;
	deadline: string;
	difficultyLevel: DifficultyLevelType;
	programmingConcepts: ProgrammingConceptType[];
	simulator?: SimulatorType;
	exerciseSolutions?: ExerciseSolutionType[];
	exercisePrerequisites: ExerciseType[];
	lecturePrerequisites: LectureType[];
};

export type StarterCodeType = {
	code?: string;
	editableLines?: string;
};

export type ExerciseSolutionType = {
	exerciseSolutionId?: number;
	studentId: number;
	studentName: string;
	exerciseSolutionContent: string;
	submittedOn: string;
	currentGrade: number;
	maxGrade: number;
	instructorComments: string;
	exerciseStatus: ExerciseStatusType;
	convertedCode: string;
};

export const EXERCISE_STATUS_ENUM = {
	SUBMITTED: 'SUBMITTED',
	GRADED: 'GRADED'
} as const;

export type ExerciseStatusType = ObjectValues<typeof EXERCISE_STATUS_ENUM>;

export type DifficultyLevelType = {
	difficultyLevelId: number;
	name: string;
};

export type ProgrammingConceptType = {
	programmingConceptId?: number;
	name: string;
	programmingConceptFeedbacks?: ProgrammingConceptFeedbackType[];
};

export type SimulatorType = {
	simulatorId?: number;
	name: string;
	appCode?: SandpackFiles;
};

export type ChatbotConversationType = {
	chatbotConversationId?: number;
	chatbotConversationMessages: ChatbotConversationMessageType[];
};

export type ChatbotConversationMessageType = {
	role: 'assistant' | 'user';
	content: string;
};

export type AccountType = {
	accountId?: number;
	firstName: string;
	lastName: string;
	dateOfBirth: string;
	email: string;
	createdAt: string;
	institution: InstitutionType;
	educationLevel: EducationLevelType;
	role: RoleType;
	profilePictureUri?: string;
};

export type InstitutionType = {
	institutionId?: number;
	name: string;
};

export type EducationLevelType = {
	educationLevelId?: number;
	name: string;
};

export type RoleType = {
	roleId?: number;
	name: string;
	permissions: PermissionType[];
};

export type PermissionType = {
	permissionId?: number;
	name: string;
	resourceId: number;
};

export type CourseType = {
	courseId?: number;
	title: string;
	description: string;
	createdAt: string;
	instructor: AccountType;
	students: AccountType[];
	// Backend returns these as ID lists; full lecture/exercise objects are
	// fetched separately via /lectures/all and /exercises/all.
	lectures: number[];
	exercises: number[];
};

export type LectureType = {
	lectureId?: number;
	name: string;
	lectureSlidesUri: string;
};

export type ResourceType = {
	resourceId: number;
	name: string;
	permissions: PermissionType[];
};

export type ProgrammingConceptDifficultyAverageType = {
	programmingConceptName: string;
	difficultyAverage: number;
	maxDifficulty: number;
};

export type ExerciseFeedbackSummaryType = {
	programmingConceptDifficultyAverages: ProgrammingConceptDifficultyAverageType[];
};

export type ProgrammingConceptFeedbackType = {
	programmingConceptId?: number;
	difficulty: number;
};

export type SimulatorAIChatMessage = {
	role: 'user' | 'assistant';
	content: string;
	updatedCode?: string | null;
};
