import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

# Routes
from src.code_assistant.infrastructure.fastapi.routes import (
    account_routes, authentication_routes, chatbot_conversation_routes, course_routes,
    exercise_routes, exercise_feedback_routes, exercise_solution_routes,
    lecture_routes, role_routes, simulator_routes, difficulty_level_routes,
    education_level_routes, permission_routes, resource_routes, institution_ai_config_routes,
)


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("code_assistant")


app = FastAPI(redirect_slashes=False)

allowed_origins = [
    "http://localhost:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    if isinstance(exc, StarletteHTTPException):
        raise exc

    logger.exception(
        "Unhandled exception on %s %s",
        request.method,
        request.url.path,
    )
    return JSONResponse(
        status_code=500,
        content={"detail": "Unexpected Error"},
    )


app.include_router(account_routes.router, prefix="/accounts")
app.include_router(authentication_routes.router, prefix="/auth")
app.include_router(chatbot_conversation_routes.router, prefix="/chatbot_conversations")
app.include_router(course_routes.router, prefix="/courses")
app.include_router(exercise_routes.router, prefix="/exercises")
app.include_router(exercise_feedback_routes.router, prefix="/exercise_feedbacks")
app.include_router(exercise_solution_routes.router, prefix="/exercise_solutions")
app.include_router(lecture_routes.router, prefix="/lectures")
app.include_router(role_routes.router, prefix="/roles")
app.include_router(simulator_routes.router, prefix="/simulators")
app.include_router(difficulty_level_routes.router, prefix="/difficulty_levels")
app.include_router(education_level_routes.router, prefix="/education_levels")
app.include_router(permission_routes.router, prefix="/permissions")
app.include_router(resource_routes.router, prefix="/resources")
app.include_router(institution_ai_config_routes.router, prefix="/institution_ai_config")