import { EducationLevelType, InstitutionType, RoleType } from "./entity-types";

export type SessionType = {
	accountId?: number;
	email: string;
	role: RoleType;
	institution: InstitutionType;
	firstName: string;
	lastName: string;
	profilePictureUri?: string;
	dateOfBirth: string;
	educationLevel: EducationLevelType;
};