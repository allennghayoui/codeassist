'use client';

import { useEffect, useState } from 'react';
import {
	DateFormatType,
	formatDateFromStringToLocalTimezone
} from '@/lib/utils';

interface FormattedDateProps {
	date: string | null;
	format: DateFormatType;
}

const FormattedDate = ({ date, format }: FormattedDateProps) => {
	const [formatted, setFormatted] = useState<string | null>(null);

	useEffect(() => {
		setFormatted(
			date ? formatDateFromStringToLocalTimezone(date, format) : '---'
		);
	}, [date, format]);

	if (!formatted) return null;

	return <span>{formatted}</span>;
};

export default FormattedDate;
