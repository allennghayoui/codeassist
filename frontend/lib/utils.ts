import { type ClassValue, clsx } from 'clsx';
import { twMerge } from 'tailwind-merge';
import moment from 'moment-timezone';
import type { PermissionType } from './types/entity-types';
import { toast } from 'sonner';
import { ReadonlyURLSearchParams } from 'next/navigation';
import { ColumnFiltersState } from '@tanstack/react-table';

export function cn(...inputs: ClassValue[]) {
	return twMerge(clsx(inputs));
}

export function formatFullName(firstName: string, lastName: string) {
	return `${firstName} ${lastName}`;
}

export function getNameInitials(firstName: string, lastName: string) {
	return `${firstName[0]}.${lastName[0]}.`;
}

export function checkPermission(
	targetPermissionName: string,
	permissions?: PermissionType[]
) {
	if (!permissions) throw new Error('No permissions provided.');

	for (const permission of permissions) {
		if (permission.name === targetPermissionName) return true;
	}

	return false;
}

export const DATE_FORMAT_ENUM = {
	DD_MM_YYYY: 'DD-MM-YYYY',
	DD_MM_YYYY_hh_mm: 'DD-MM-YYYY hh:mm',
	DD_MM_YYYY_hh_mm_ss: 'DD-MM-YYYY hh:mm:ss',
	DD_MM_YYYY_hh_mm_A: 'DD-MM-YYYY hh:mm A',
	DD_MM_YYYY_hh_mm_ss_A: 'DD-MM-YYYY hh:mm:ss A'
} as const;

type ObjectValues<T> = T[keyof T];

export type DateFormatType = ObjectValues<typeof DATE_FORMAT_ENUM>;

export function formatDateFromStringToLocalTimezone(
	dateString: string,
	format: DateFormatType
) {
	return moment(dateString).format(format);
}

export function ConvertStringToNumberArray(commaSeparatedString: string) {
	// convert a string of numbers to an array of numbers

	let arrayOfStrings;

	if (
		commaSeparatedString[0] === ',' &&
		commaSeparatedString[commaSeparatedString.length - 1] === ','
	) {
		arrayOfStrings = commaSeparatedString
			.substring(1, commaSeparatedString.length - 1)
			.split(',');
	} else if (commaSeparatedString[0] === ',') {
		arrayOfStrings = commaSeparatedString.substring(0).split(',');
	} else if (commaSeparatedString[commaSeparatedString.length - 1] === ',') {
		arrayOfStrings = commaSeparatedString
			.substring(0, commaSeparatedString.length - 1)
			.split(',');
	} else {
		arrayOfStrings = commaSeparatedString.split(',');
	}

	return arrayOfStrings.map(stringElement => parseInt(stringElement));
}

export function buildMetadataURI(name: string, id: number) {
	// build a URI from the name and the id of the asset
	return encodeURI(name + ' ' + id);
}

export function extractMetadataFromURI(uri: string) {
	// extract the name and id from uri of an asset
	const elementArray = decodeURI(uri).split(' ');

	const id = parseInt(elementArray.at(-1)!);

	const name = elementArray.slice(0, -1).join(' ');

	return { id, name };
}

export function checkEditableLineRange(
	editableLines?: string,
	lineCount?: number
) {
	// checks that editable lines fall within the range of the lines used in
	// the editor

	if (lineCount && editableLines) {
		const sortedEditableLinesNumbers =
			ConvertStringToNumberArray(editableLines).sort();

		if (
			sortedEditableLinesNumbers[sortedEditableLinesNumbers.length - 1] >=
			lineCount
		) {
			return false;
		}

		return true;
	}
}

export function buildAccountFilters(
	filtersArray: string[],
	searchParams: ReadonlyURLSearchParams
) {
	const filters =
		filtersArray ??
		[searchParams.get('name'), searchParams.get('role')].filter(
			filter => filter !== null
		);

	return filters.join('&');
}

export function buildExerciseSolutionFilters(
	filtersArray: string[],
	searchParams: ReadonlyURLSearchParams
) {
	const filters =
		filtersArray ??
		[searchParams.get('exercise_status_name')].filter(
			filter => filter !== null
		);

	return filters.join('&');
}

export function buildCourseFilters(
	filtersArray: string[],
	searchParams: ReadonlyURLSearchParams
) {
	const filters =
		filtersArray ??
		[searchParams.get('instructor'), searchParams.get('title')].filter(
			filter => filter !== null
		);

	return filters.join('&');
}

export function buildFilters(
	buildFilterStrategy: (
		filtersArray: string[],
		searchParams: ReadonlyURLSearchParams
	) => string,
	filters: ColumnFiltersState,
	searchParams: ReadonlyURLSearchParams
) {
	const filtersArray: string[] = [];

	filters.map(filter => {
		if (filter.value !== '') {
			return filtersArray.push(`${filter.id}=${filter.value}`);
		}
	});

	return buildFilterStrategy(filtersArray, searchParams);
}

export function buildSearchParams({
	page,
	sortId,
	sortDir,
	filters
}: {
	page?: number;
	sortId?: string;
	sortDir?: string;
	filters?: string[] | string;
}) {
	if (!filters) {
		// Clearing filters
		return `?page=${page}&sortId=${sortId}&sortDir=${sortDir}`;
	}

	return `?page=${page}&sortId=${sortId}&sortDir=${sortDir}${filters ? `&${filters}` : ''}`;
}

export function checkForUploadthingPrefix(fileUri?: string) {
	if (!fileUri) {
		toast.error('No file URI provided');
		return;
	}

	const uploadThingPrefix = 'https://utfs.io/f/';

	return fileUri.startsWith(uploadThingPrefix);
}
