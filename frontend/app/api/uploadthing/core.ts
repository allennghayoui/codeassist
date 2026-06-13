import { fetchSession } from "@/lib/fetch-data/fetch-session";
import { createUploadthing, type FileRouter } from "uploadthing/next";
import { UploadThingError } from "uploadthing/server";

const f = createUploadthing();


// FileRouter for your app, can contain multiple FileRoutes
export const utFileRouter = {
    lectureSlidesUploader: f({ pdf: { maxFileSize: "4MB", maxFileCount: 1}, blob: { maxFileSize: "4MB", maxFileCount: 1 }})
    .middleware(async () => {
        const session = await fetchSession();

        if (!session) throw new UploadThingError("Unauthorized");

        return { accountId: session.accountId };
    })
    .onUploadComplete(async ({metadata, file}) => {

        return { accountId: metadata.accountId, fileUri: file.url };
    }),


    imageUploader: f({ image: { maxFileSize: "4MB", maxFileCount: 1 } })
        .middleware(async () => {
            const session = await fetchSession();

            if (!session) throw new UploadThingError("Unauthorized");

            return { accountId: session.accountId };
        })
        .onUploadComplete(async ({ metadata, file }) => {

            return { accountId: metadata.accountId, fileUri: file.url };
        }),
    } satisfies FileRouter;

export type UTFileRouter = typeof utFileRouter;