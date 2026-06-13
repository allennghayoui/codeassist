import { UTFileRouter } from "@/app/api/uploadthing/core";
import { uploadFiles } from "@/lib/uploadthing";
import { useEffect, useState } from "react";
import { toast } from "sonner";

export const useUploadFile = ( endpoint: keyof UTFileRouter, defaultFileURI?: string) => {
    const [file, setFile] = useState<File | undefined>(undefined);

	const [fileURI, setFileURI] = useState<string | undefined>(defaultFileURI);

	useEffect(() => {
		if (!file) {
			return;
		}

		const memoryURI = URL.createObjectURL(file);
		setFileURI(memoryURI);

		return () => URL.revokeObjectURL(memoryURI);
	}, [file]);

	async function uploadFile(file: File) {

		try {
			const response = await uploadFiles(endpoint, {
				files: [file]
			});

			return response[0];
		} catch (error) {
			if (error instanceof Error) {
				toast.error(error.message);
			} else {
				throw error;
			}
		}
	}

    return {
        file, fileURI, uploadFile, setFile
    }
}