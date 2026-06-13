import { UnauthorizedError } from "../exceptions";
import { LectureType } from "../types/entity-types"
import { getSessionCookie } from "@/lib/auth-utils"

export async function fetchLecture(lectureId: number): Promise<LectureType> {
    const sessionCookie = getSessionCookie();
    
    const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/lectures/${lectureId}`,
        {
            headers: {
                Cookie: `id=${sessionCookie?.value}`
            },
            cache: 'no-store'
        }
    )

    if (response.status === 401) throw new UnauthorizedError;

    return response.json()
}


export async function fetchCourseLectures(targetCourseId: number): Promise<LectureType[]> {
    const sessionCookie = getSessionCookie();
    
    const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/lectures/all/?targetCourseId=${targetCourseId}`,
        {
            headers: {
                Cookie: `id=${sessionCookie?.value}`
            },
            cache: 'no-store'
        }
    )

    if (response.status === 401) throw new UnauthorizedError;

    return response.json()
}

