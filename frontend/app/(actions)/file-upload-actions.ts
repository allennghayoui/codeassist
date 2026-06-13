'use server';

import { getSessionCookie } from "@/lib/auth-utils";
import { UnauthorizedError } from "@/lib/exceptions";
import { checkForUploadthingPrefix } from "@/lib/utils";
import { UTApi } from "uploadthing/server";

const utapi = new UTApi();

export async function deleteFile(fileUri?: string) {
    if (!fileUri) return;
    
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError("Session expired please login again.");

    try {
        const uploadThingPrefix = "https://utfs.io/f/";

        if (!checkForUploadthingPrefix(fileUri)) throw new Error("File source unknown")

        const fileKey = fileUri.split(uploadThingPrefix)[1];
        
        await utapi.deleteFiles(fileKey);
    } catch (error) {
        throw error;
    }
}