import {
    generateUploadButton,
    generateReactHelpers
} from "@uploadthing/react";


import type { UTFileRouter } from "@/app/api/uploadthing/core";

export const UploadButton = generateUploadButton<UTFileRouter>();
export const { useUploadThing, uploadFiles } = generateReactHelpers<UTFileRouter>();