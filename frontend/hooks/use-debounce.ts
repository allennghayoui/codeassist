import React from 'react';

export const useDebounce = <T>(value: T, debounceDelayMS: number) => {
    const [debouncedValue, setDebouncedValue] = React.useState<T>(value);

	React.useEffect(() => {
			const timeoutId = setTimeout(() => {
				setDebouncedValue(value);
			}, debounceDelayMS);
			
			return () => clearTimeout(timeoutId);
	}, [value, debounceDelayMS]);

    return debouncedValue;
}