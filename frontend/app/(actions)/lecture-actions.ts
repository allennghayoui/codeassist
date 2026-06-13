'use server';

import { getSessionCookie } from "@/lib/auth-utils";
import { UnauthorizedError } from "@/lib/exceptions";
import { LectureType } from "@/lib/types/entity-types";
import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { deleteFile } from "./file-upload-actions";
import { buildMetadataURI, extractMetadataFromURI } from "@/lib/utils";

export async function saveLecture(formData: FormData, courseURI: string, lecture?: LectureType) {
    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError("Session expired please login again.");

    const {id: targetCourseId} = extractMetadataFromURI(courseURI);

    let newLecture: LectureType;

    try {
        const response = await fetch(
            `${process.env.NEXT_PUBLIC_API_URL}/lectures/${lecture?.lectureId ? `${lecture.lectureId}` : ''}?targetCourseId=${targetCourseId}`,
            {
                method: lecture?.lectureId ? 'PUT' : 'POST',
                cache: 'no-store',
                headers: {
                    Cookie: `id=${sessionCookie.value}`,
                    "Content-Type": "application/json"
                },
                // body: formData
                body: JSON.stringify({
                    // if no new URI has been set use the old URI
                    lectureSlidesUri: formData.get('lectureSlidesUri') ?? lecture?.lectureSlidesUri,
                    name: formData.get('lectureName')
                })
            }
        )

        if (response.status === 401) throw new UnauthorizedError;

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail);
        }

        newLecture = await response.json();
        
    } catch(error) {
        if (error instanceof Error) {
            return { error: error.message }
        }
        
        return { error: error as string }
    }
    revalidatePath(`/`)

    // if an old lecture is being updated do not redirect
    if (lecture?.lectureId) {
        return { message: "Successfully saved" }
    }

    const lectureURI = buildMetadataURI(newLecture.name, newLecture.lectureId!)

    // if a new lecture is created redirect to its new route
    redirect(`/courses/${courseURI}/lectures/${lectureURI}`)
}

export async function deleteLecture(courseURI: string, lecture?: LectureType) {
    if (!lecture) throw new Error("Lecture does not exist");

    const sessionCookie = getSessionCookie();

    if (!sessionCookie) throw new UnauthorizedError;

    try {
        const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/lectures/${lecture.lectureId}`,
            {
                cache: 'no-store',
                method: 'DELETE',
                headers: {
                    Cookie: `id=${sessionCookie.value}`
                }
            }
        )

        if (response.status === 401) throw new UnauthorizedError;

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail);
        }

        await deleteFile(lecture.lectureSlidesUri) 

    } catch(error) {
        if (error instanceof Error) {
            return { error: error.message }
        }
        
        return { error: error as string }
    }
    redirect(`/courses/${courseURI}`);
}