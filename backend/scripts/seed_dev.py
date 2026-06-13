"""Dev seed script. Idempotent.

Bootstraps the minimum data needed to log in and exercise the app end-to-end:

  - 1 institution: "Dev Institution"
  - 3 education levels (under that institution)
  - 3 difficulty levels (under that institution)
  - 3 roles: ADMIN, INSTRUCTOR, STUDENT (with permissions)
  - 3 accounts: admin, instructor, student
  - 1 robot simulator
  - 1 course "Intro to Python" (instructor is the instructor)
  - 1 exercise "Move The Robot" with self-running unittest `unit_tests`
  - 1 submitted exercise_solution (by the student)

Usage (run from repo root):

    docker compose -f docker-compose.dev.yml exec -e PYTHONPATH=/app backend \\
        python /app/scripts/seed_dev.py

Re-running is a no-op once the data exists (each block is guarded).
"""

import asyncio
import json
import os
from datetime import date, datetime, timezone

from sqlalchemy import select, func

from src.code_assistant.infrastructure.db_config import (
    SessionLocal,
    InstitutionDBModel,
    RoleDBModel,
    t_role_permission_db_model,
    AccountDBModel,
    DifficultyLevelDBModel,
    SimulatorDBModel,
    CourseDBModel,
    ExerciseDBModel,
    ExerciseSolutionDBModel,
)
from src.code_assistant.domain.entities.permission import PermissionCategories
from src.code_assistant.domain.entities.exercise_status import ExerciseStatus
from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage

# Usecases
from src.code_assistant.application.usecases.education_level_usecases.\
    create_education_level_usecase import CreateEducationLevelUsecase
from src.code_assistant.application.usecases.account_usecases.\
    create_account_usecase import CreateAccountUsecase

# DTOs
from src.code_assistant.application.dtos.requests.education_level_request_dtos.\
    create_education_level_request_dto import CreateEducationLevelRequestDTO
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    create_account_request_dto import CreateAccountRequestDTO

# Repos / services
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.education_level_repository import (
    EducationLevelRepository,
)
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.account_repository import (
    AccountRepository,
)
from src.code_assistant.infrastructure.password_hasher import PasswordHasher

# Scripts
from scripts.create_institution import create_institution


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

DEV_INSTITUTION = {"name": "Dev Institution"}

DEV_ADMIN = {
    "first_name": "Dev",
    "last_name": "Admin",
    "email": os.getenv("DEV_ADMIN_EMAIL", "admin@example.com"),
    "password": os.getenv("DEV_ADMIN_PASSWORD", "admin123"),
}
DEV_INSTRUCTOR = {
    "first_name": "Dev",
    "last_name": "Instructor",
    "email": os.getenv("DEV_INSTRUCTOR_EMAIL", "instructor@example.com"),
    "password": os.getenv("DEV_INSTRUCTOR_PASSWORD", "instructor123"),
}
DEV_STUDENT = {
    "first_name": "Dev",
    "last_name": "Student",
    "email": os.getenv("DEV_STUDENT_EMAIL", "student@example.com"),
    "password": os.getenv("DEV_STUDENT_PASSWORD", "student123"),
}

EDUCATION_LEVELS = ["Undergraduate", "Graduate", "K-12"]

ROLE_NAMES = ["ADMIN", "INSTRUCTOR", "STUDENT"]

PERMISSION_CATEGORY_FOR_ROLE = {
    "ADMIN": "Administration",
    "INSTRUCTOR": "Authoring",
    "STUDENT": "Studying",
}

DIFFICULTY_LEVELS = ["Easy", "Intermediate", "Hard"]

COURSE = {"title": "Intro to Python"}

# ---------------------------------------------------------------------------
# Robot Simulator App Code (plain App.tsx source — stored as text)
# ---------------------------------------------------------------------------
ROBOT_SIMULATOR = {"name": "Robot Simulator"}

_ROBOT_SIMULATOR_APP_TSX = (
    "import { useRef, useEffect, useState } from 'react';\n"
    "\n"
    "interface AppProps {\n"
    "  studentCode: string;\n"
    "}\n"
    "\n"
    "interface Position {\n"
    "  x: number;\n"
    "  y: number;\n"
    "}\n"
    "\n"
    "interface WorldState {\n"
    "  robot: Position;\n"
    "  target: Position;\n"
    "  moves: Position[];\n"
    "  reached: boolean;\n"
    "}\n"
    "\n"
    "const GRID_SIZE = 10;\n"
    "const CANVAS_WIDTH = 400;\n"
    "const CANVAS_HEIGHT = 400;\n"
    "const CELL_WIDTH = CANVAS_WIDTH / GRID_SIZE;\n"
    "const CELL_HEIGHT = CANVAS_HEIGHT / GRID_SIZE;\n"
    "const ANIMATION_DELAY_MS = 300;\n"
    "\n"
    "const DEFAULT_STATE: WorldState = {\n"
    "  robot: { x: 0, y: 0 },\n"
    "  target: { x: 7, y: 5 },\n"
    "  moves: [],\n"
    "  reached: false,\n"
    "};\n"
    "\n"
    "export default function App({ studentCode }: AppProps) {\n"
    "  const canvasRef = useRef<HTMLCanvasElement | null>(null);\n"
    "  const animationRef = useRef<number | null>(null);\n"
    "  const [state, setState] = useState<WorldState>(DEFAULT_STATE);\n"
    "\n"
    "  useEffect(() => {\n"
    "    if (!studentCode) {\n"
    "      setState(DEFAULT_STATE);\n"
    "      return;\n"
    "    }\n"
    "    try {\n"
    "      const parsed = JSON.parse(studentCode);\n"
    "      setState(parsed);\n"
    "    } catch {\n"
    "      console.error('Invalid simulator data:', studentCode);\n"
    "    }\n"
    "  }, [studentCode]);\n"
    "\n"
    "  useEffect(() => {\n"
    "    if (animationRef.current) clearTimeout(animationRef.current);\n"
    "\n"
    "    if (!state.moves.length) {\n"
    "      draw(state.robot, state.target, false);\n"
    "      return;\n"
    "    }\n"
    "\n"
    "    let step = 0;\n"
    "\n"
    "    const animate = () => {\n"
    "      const current = step < state.moves.length\n"
    "        ? state.moves[step]\n"
    "        : state.moves[state.moves.length - 1];\n"
    "\n"
    "      const reached =\n"
    "        current.x === state.target.x && current.y === state.target.y;\n"
    "\n"
    "      draw(current, state.target, reached);\n"
    "\n"
    "      if (step < state.moves.length - 1) {\n"
    "        step++;\n"
    "        animationRef.current = window.setTimeout(animate, ANIMATION_DELAY_MS);\n"
    "      }\n"
    "    };\n"
    "\n"
    "    animate();\n"
    "\n"
    "    return () => {\n"
    "      if (animationRef.current) clearTimeout(animationRef.current);\n"
    "    };\n"
    "  }, [state]);\n"
    "\n"
    "  const draw = (\n"
    "    robot: Position,\n"
    "    target: Position,\n"
    "    reached: boolean\n"
    "  ) => {\n"
    "    const canvas = canvasRef.current;\n"
    "    if (!canvas) return;\n"
    "    const ctx = canvas.getContext('2d');\n"
    "    if (!ctx) return;\n"
    "\n"
    "    ctx.clearRect(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT);\n"
    "\n"
    "    // Draw grid\n"
    "    ctx.beginPath();\n"
    "    for (let x = 0; x <= CANVAS_WIDTH; x += CELL_WIDTH) {\n"
    "      ctx.moveTo(x, 0);\n"
    "      ctx.lineTo(x, CANVAS_HEIGHT);\n"
    "    }\n"
    "    for (let y = 0; y <= CANVAS_HEIGHT; y += CELL_HEIGHT) {\n"
    "      ctx.moveTo(0, y);\n"
    "      ctx.lineTo(CANVAS_WIDTH, y);\n"
    "    }\n"
    "    ctx.strokeStyle = '#94a3b8';\n"
    "    ctx.stroke();\n"
    "\n"
    "    // Draw target cell\n"
    "    ctx.fillStyle = reached ? '#86efac' : '#fde68a';\n"
    "    ctx.fillRect(\n"
    "      target.x * CELL_WIDTH + 1,\n"
    "      target.y * CELL_HEIGHT + 1,\n"
    "      CELL_WIDTH - 2,\n"
    "      CELL_HEIGHT - 2\n"
    "    );\n"
    "\n"
    "    // Draw target emoji\n"
    "    ctx.font = `${CELL_WIDTH * 0.6}px sans-serif`;\n"
    "    ctx.textAlign = 'center';\n"
    "    ctx.textBaseline = 'middle';\n"
    "    ctx.fillText(\n"
    "      '🎯',\n"
    "      target.x * CELL_WIDTH + CELL_WIDTH / 2,\n"
    "      target.y * CELL_HEIGHT + CELL_HEIGHT / 2\n"
    "    );\n"
    "\n"
    "    // Draw robot\n"
    "    ctx.fillStyle = reached ? '#22c55e' : '#3b82f6';\n"
    "    ctx.beginPath();\n"
    "    ctx.arc(\n"
    "      robot.x * CELL_WIDTH + CELL_WIDTH / 2,\n"
    "      robot.y * CELL_HEIGHT + CELL_HEIGHT / 2,\n"
    "      CELL_WIDTH / 2 - 4,\n"
    "      0,\n"
    "      Math.PI * 2\n"
    "    );\n"
    "    ctx.fill();\n"
    "\n"
    "    // Draw robot emoji\n"
    "    ctx.font = `${CELL_WIDTH * 0.6}px sans-serif`;\n"
    "    ctx.textAlign = 'center';\n"
    "    ctx.textBaseline = 'middle';\n"
    "    ctx.fillText(\n"
    "      '🤖',\n"
    "      robot.x * CELL_WIDTH + CELL_WIDTH / 2,\n"
    "      robot.y * CELL_HEIGHT + CELL_HEIGHT / 2\n"
    "    );\n"
    "\n"
    "    // Draw status\n"
    "    ctx.fillStyle = reached ? '#16a34a' : '#374151';\n"
    "    ctx.font = 'bold 13px sans-serif';\n"
    "    ctx.textAlign = 'center';\n"
    "    ctx.textBaseline = 'top';\n"
    "    ctx.fillText(\n"
    "      reached ? '✅ Target reached!' : `Target: (${target.x}, ${target.y})`,\n"
    "      CANVAS_WIDTH / 2,\n"
    "      4\n"
    "    );\n"
    "  };\n"
    "\n"
    "  return (\n"
    "    <canvas\n"
    "      ref={canvasRef}\n"
    "      width={CANVAS_WIDTH}\n"
    "      height={CANVAS_HEIGHT}\n"
    "    />\n"
    "  );\n"
    "}\n"
)

 
ROBOT_SIMULATOR_APP_CODE = json.dumps({
    "/styles.css": {
        "code": (
            "body {\n"
            "  margin: 0;\n"
            "  display: flex;\n"
            "  align-items: center;\n"
            "  justify-content: center;\n"
            "  min-height: 100vh;\n"
            "  background: #f8fafc;\n"
            "  font-family: system-ui, sans-serif;\n"
            "}\n"
            "\n"
            "canvas {\n"
            "  border: 2px solid #cbd5e1;\n"
            "  background: #ffffff;\n"
            "  border-radius: 4px;\n"
            "}"
        ),
        "hidden": True,
    },
    "/tsconfig.json": {
        "hidden": True,
        "readOnly": True,
        "code": (
            "{\n"
            "    \"include\": [\n"
            "      \"./**/*\"\n"
            "    ],\n"
            "    \"compilerOptions\": {\n"
            "      \"strict\": true,\n"
            "      \"esModuleInterop\": true,\n"
            "      \"lib\": [ \"dom\", \"es2015\" ],\n"
            "      \"jsx\": \"react-jsx\"\n"
            "    }\n"
            "}"
        ),
    },
    "/App.tsx": {
        "active": True,
        "code": _ROBOT_SIMULATOR_APP_TSX,
    },
    "/index.tsx": {
        "hidden": False,
        "readOnly": False,
        "code": (
            "import { StrictMode } from \"react\";\n"
            "import { createRoot } from \"react-dom/client\";\n"
            "import \"./styles.css\";\n"
            "\n"
            "import App from \"./App\";\n"
            "\n"
            "const root = createRoot(document.getElementById(\"root\")!);\n"
            "root.render(\n"
            "  <StrictMode>\n"
            "    <App studentCode=\"\" />\n"
            "  </StrictMode>\n"
            ");"
        ),
    },
    "/public/index.html": {
        "hidden": True,
        "readOnly": True,
        "code": (
            "<!DOCTYPE html>\n"
            "<html lang=\"en\">\n"
            "  <head>\n"
            "    <meta charset=\"UTF-8\">\n"
            "    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n"
            "    <title>Simulator</title>\n"
            "  </head>\n"
            "  <body>\n"
            "    <div id=\"root\"></div>\n"
            "  </body>\n"
            "</html>"
        ),
    },
    "/package.json": {
        "code": (
            "{\n"
            "  \"dependencies\": {\n"
            "    \"react\": \"^18.0.0\",\n"
            "    \"react-dom\": \"^18.0.0\"\n"
            "  },\n"
            "  \"main\": \"/index.tsx\",\n"
            "  \"devDependencies\": {}\n"
            "}"
        ),
    },
})


# 
# ---------------------------------------------------------------------------
# Robot Exercise Data
# ---------------------------------------------------------------------------

EXERCISE_GIVEN = (
    '{"type":"doc","content":[{"type":"paragraph","content":[{"type":"text",'
    '"marks":[{"type":"bold"}],"text":"Robot Navigation"}]},{"type":"paragraph",'
    '"content":[{"type":"text","text":"A robot starts at position (0, 0) on a 10x10'
    ' grid. Your goal is to move the robot to position (7, 5)."}]},{"type":"paragraph",'
    '"content":[{"type":"text","text":"You have access to a "},{"type":"text","marks":'
    '[{"type":"code"}],"text":"Robot"},{"type":"text","text":" object with the following'
    ' methods:"}]},{"type":"bulletList","content":[{"type":"listItem","content":[{"type":'
    '"paragraph","content":[{"type":"text","marks":[{"type":"code"}],"text":"robot.move_right()"}'
    ',{"type":"text","text":" — moves the robot one step to the right"}]}]},{"type":"listItem",'
    '"content":[{"type":"paragraph","content":[{"type":"text","marks":[{"type":"code"}],"text":'
    '"robot.move_left()"},{"type":"text","text":" — moves the robot one step to the left"}]}]},'
    '{"type":"listItem","content":[{"type":"paragraph","content":[{"type":"text","marks":[{"type":'
    '"code"}],"text":"robot.move_up()"},{"type":"text","text":" — moves the robot one step up"}]}]},'
    '{"type":"listItem","content":[{"type":"paragraph","content":[{"type":"text","marks":[{"type":'
    '"code"}],"text":"robot.move_down()"},{"type":"text","text":" — moves the robot one step down"}]}]}]},'
    '{"type":"paragraph","content":[{"type":"text","text":"The robot cannot move outside the grid '
    'boundaries (0-9 on both axes). Write your solution inside the "},{"type":"text","marks":[{"type":'
    '"code"}],"text":"Solution"},{"type":"text","text":" class."}]}]}'
)

STARTER_CODE = {
    "code": (
        "import json\n"
        "\n"
        "class Robot:\n"
        "    def __init__(self):\n"
        "        self.x = 0\n"
        "        self.y = 0\n"
        "        self.moves = [{\"x\": self.x, \"y\": self.y}]\n"
        "\n"
        "    def move_right(self):\n"
        "        self.x = min(self.x + 1, 9)\n"
        "        self.moves.append({\"x\": self.x, \"y\": self.y})\n"
        "\n"
        "    def move_left(self):\n"
        "        self.x = max(self.x - 1, 0)\n"
        "        self.moves.append({\"x\": self.x, \"y\": self.y})\n"
        "\n"
        "    def move_up(self):\n"
        "        self.y = max(self.y - 1, 0)\n"
        "        self.moves.append({\"x\": self.x, \"y\": self.y})\n"
        "\n"
        "    def move_down(self):\n"
        "        self.y = min(self.y + 1, 9)\n"
        "        self.moves.append({\"x\": self.x, \"y\": self.y})\n"
        "\n"
        "    def get_state(self):\n"
        "        target = {\"x\": 7, \"y\": 5}\n"
        "        return json.dumps({\n"
        "            \"robot\": {\"x\": self.x, \"y\": self.y},\n"
        "            \"target\": target,\n"
        "            \"moves\": self.moves,\n"
        "            \"reached\": self.x == target[\"x\"] and self.y == target[\"y\"]\n"
        "        })\n"
        "\n"
        "\n"
        "robot = Robot()\n"
        "\n"
        "\n"
        "class Solution:\n"
        "    def navigate(self):\n"
        "        ###### WRITE YOUR CODE BELOW ######\n"
        "        pass\n"
        "        ###### WRITE YOUR CODE ABOVE ######\n"
        "        print(robot.get_state())\n"
        "\n"
        "\n"
        "Solution().navigate()\n"
    ),
    "editableLines": "40-42",
}

PROPOSED_SOLUTION = (
    "class Solution:\n"
    "    def navigate(self):\n"
    "        for _ in range(7):\n"
    "            robot.move_right()\n"
    "        for _ in range(5):\n"
    "            robot.move_down()\n"
    "        print(robot.get_state())\n"
)

UNIT_TESTS = (
    "import unittest\n"
    "import json\n"
    "\n"
    "class TestRobotNavigation(unittest.TestCase):\n"
    "\n"
    "    def test_reaches_target_x(self):\n"
    "        self.assertEqual(robot.x, 7,\n"
    "            f\"Expected robot.x to be 7 but got {robot.x}\"\n"
    "        )\n"
    "\n"
    "    def test_reaches_target_y(self):\n"
    "        self.assertEqual(robot.y, 5,\n"
    "            f\"Expected robot.y to be 5 but got {robot.y}\"\n"
    "        )\n"
    "\n"
    "    def test_stays_within_bounds(self):\n"
    "        for move in robot.moves:\n"
    "            self.assertGreaterEqual(move[\"x\"], 0, \"Robot moved out of bounds (x < 0)\")\n"
    "            self.assertLessEqual(move[\"x\"], 9, \"Robot moved out of bounds (x > 9)\")\n"
    "            self.assertGreaterEqual(move[\"y\"], 0, \"Robot moved out of bounds (y < 0)\")\n"
    "            self.assertLessEqual(move[\"y\"], 9, \"Robot moved out of bounds (y > 9)\")\n"
    "\n"
    "    def test_simulator_output_is_valid_json(self):\n"
    "        state = json.loads(robot.get_state())\n"
    "        self.assertIn(\"robot\", state)\n"
    "        self.assertIn(\"target\", state)\n"
    "        self.assertIn(\"moves\", state)\n"
    "        self.assertIn(\"reached\", state)\n"
    "\n"
    "    def test_reached_is_true(self):\n"
    "        state = json.loads(robot.get_state())\n"
    "        self.assertTrue(state[\"reached\"],\n"
    "            \"Robot did not reach the target position (7, 5)\"\n"
    "        )\n"
    "\n"
    "unittest.main()\n"
)

STUDENT_SOLUTION = (
    "import json\n"
    "\n"
    "class Robot:\n"
    "    def __init__(self):\n"
    "        self.x = 0\n"
    "        self.y = 0\n"
    "        self.moves = [{\"x\": self.x, \"y\": self.y}]\n"
    "\n"
    "    def move_right(self):\n"
    "        self.x = min(self.x + 1, 9)\n"
    "        self.moves.append({\"x\": self.x, \"y\": self.y})\n"
    "\n"
    "    def move_left(self):\n"
    "        self.x = max(self.x - 1, 0)\n"
    "        self.moves.append({\"x\": self.x, \"y\": self.y})\n"
    "\n"
    "    def move_up(self):\n"
    "        self.y = max(self.y - 1, 0)\n"
    "        self.moves.append({\"x\": self.x, \"y\": self.y})\n"
    "\n"
    "    def move_down(self):\n"
    "        self.y = min(self.y + 1, 9)\n"
    "        self.moves.append({\"x\": self.x, \"y\": self.y})\n"
    "\n"
    "    def get_state(self):\n"
    "        target = {\"x\": 7, \"y\": 5}\n"
    "        return json.dumps({\n"
    "            \"robot\": {\"x\": self.x, \"y\": self.y},\n"
    "            \"target\": target,\n"
    "            \"moves\": self.moves,\n"
    "            \"reached\": self.x == target[\"x\"] and self.y == target[\"y\"]\n"
    "        })\n"
    "\n"
    "\n"
    "robot = Robot()\n"
    "\n"
    "\n"
    "class Solution:\n"
    "    def navigate(self):\n"
    "        for _ in range(7):\n"
    "            robot.move_right()\n"
    "        for _ in range(5):\n"
    "            robot.move_down()\n"
    "        print(robot.get_state())\n"
    "\n"
    "\n"
    "Solution().navigate()\n"
)

ROBOT_EXERCISE = {
    "title": "Move The Robot",
    "given": EXERCISE_GIVEN,
    "programming_language": ProgrammingLanguage.PYTHON,
    "starter_code": STARTER_CODE,
    "unit_tests": UNIT_TESTS,
    "proposed_solution": PROPOSED_SOLUTION,
    "programming_concepts": ["loops"],
    "max_grade": 100,
    "difficulty_level_name": "Intermediate",
    "deadline": None,
}


# ---------------------------------------------------------------------------
# Seed helpers
# ---------------------------------------------------------------------------

async def _is_seeded(db) -> bool:
    """Seeding is considered complete only when the student account exists —
    the last thing created in _seed_base."""
    result = await db.execute(
        select(AccountDBModel).filter(
            func.lower(AccountDBModel.email) == DEV_STUDENT["email"].lower()
        )
    )
    return result.scalar_one_or_none() is not None


async def _seed_roles(db, institution_id: int) -> None:
    """Insert ADMIN, INSTRUCTOR, and STUDENT roles with their permissions."""
    for role_name in ROLE_NAMES:
        existing = (await db.execute(
            select(RoleDBModel).filter_by(
                institution_id=institution_id,
                name=role_name,
            )
        )).scalar_one_or_none()

        if existing is not None:
            continue

        role = RoleDBModel(institution_id=institution_id, name=role_name)
        db.add(role)
        await db.flush()

        for permission in PermissionCategories.permissions_of(
            PERMISSION_CATEGORY_FOR_ROLE[role_name]
        ):
            await db.execute(
                t_role_permission_db_model.insert().values(
                    role_id=role.role_id,
                    permission=permission.value,
                )
            )
        await db.commit()
        print(
            f"seed: '{role_name}' role created with "
            f"{len(list(PermissionCategories.permissions_of(PERMISSION_CATEGORY_FOR_ROLE[role_name])))} "
            "permissions"
        )


async def _seed_base(db) -> None:
    """Seed institution, education levels, roles, and accounts."""
    institution_id = await create_institution(db, DEV_INSTITUTION["name"])
    print(f"seed: institution '{DEV_INSTITUTION['name']}' (id={institution_id}) created")

    for level_name in EDUCATION_LEVELS:
        await CreateEducationLevelUsecase(
            education_level_repository=EducationLevelRepository(db),
        ).execute(CreateEducationLevelRequestDTO(
            institution_id=institution_id, name=level_name,
        ))
    print(f"seed: {len(EDUCATION_LEVELS)} education levels created")

    await _seed_roles(db, institution_id)

    await CreateAccountUsecase(
        account_repository=AccountRepository(db),
        password_hasher=PasswordHasher(),
    ).execute(CreateAccountRequestDTO(
        first_name=DEV_ADMIN["first_name"],
        last_name=DEV_ADMIN["last_name"],
        date_of_birth=date(2000, 1, 1),
        email=DEV_ADMIN["email"],
        password=DEV_ADMIN["password"],
        password_reset_required=False,
        created_at=datetime.now(timezone.utc),
        institution_id=institution_id,
        education_level_name=EDUCATION_LEVELS[0],
        role_name=ROLE_NAMES[0],
    ))
    print(f"seed: admin account '{DEV_ADMIN['email']}' created")

    await CreateAccountUsecase(
        account_repository=AccountRepository(db),
        password_hasher=PasswordHasher(),
    ).execute(CreateAccountRequestDTO(
        first_name=DEV_INSTRUCTOR["first_name"],
        last_name=DEV_INSTRUCTOR["last_name"],
        date_of_birth=date(2000, 1, 1),
        email=DEV_INSTRUCTOR["email"],
        password=DEV_INSTRUCTOR["password"],
        password_reset_required=False,
        created_at=datetime.now(timezone.utc),
        institution_id=institution_id,
        education_level_name=EDUCATION_LEVELS[1],
        role_name=ROLE_NAMES[1],
    ))
    print(f"seed: instructor account '{DEV_INSTRUCTOR['email']}' created")

    await CreateAccountUsecase(
        account_repository=AccountRepository(db),
        password_hasher=PasswordHasher(),
    ).execute(CreateAccountRequestDTO(
        first_name=DEV_STUDENT["first_name"],
        last_name=DEV_STUDENT["last_name"],
        date_of_birth=date(2000, 1, 1),
        email=DEV_STUDENT["email"],
        password=DEV_STUDENT["password"],
        password_reset_required=False,
        created_at=datetime.now(timezone.utc),
        institution_id=institution_id,
        education_level_name=EDUCATION_LEVELS[0],
        role_name=ROLE_NAMES[2],
    ))
    print(f"seed: student account '{DEV_STUDENT['email']}' created")


async def _seed_difficulty_levels(db) -> None:
    """Insert difficulty levels for the institution."""
    for name in DIFFICULTY_LEVELS:
        existing = (await db.execute(
            select(DifficultyLevelDBModel).filter_by(
                name=name,
            )
        )).scalar_one_or_none()

        if existing is not None:
            continue

        difficulty = DifficultyLevelDBModel(
            name=name,
        )
        db.add(difficulty)
        await db.flush()
        await db.commit()
        print(f"seed: difficulty level '{name}' created")


async def _seed_simulator(db, institution_id: int) -> int:
    """Insert the robot simulator, return its id."""
    existing = (await db.execute(
        select(SimulatorDBModel).filter_by(
            institution_id=institution_id,
            name=ROBOT_SIMULATOR["name"],
        )
    )).scalar_one_or_none()

    if existing is not None:
        print(f"seed: simulator '{ROBOT_SIMULATOR['name']}' already exists (id={existing.simulator_id}); skipping")
        return existing.simulator_id

    simulator = SimulatorDBModel(
        institution_id=institution_id,
        name=ROBOT_SIMULATOR["name"],
        app_code=ROBOT_SIMULATOR_APP_CODE,
    )
    db.add(simulator)
    await db.flush()
    await db.commit()
    print(f"seed: simulator '{ROBOT_SIMULATOR['name']}' (id={simulator.simulator_id}) created")
    return simulator.simulator_id


async def _seed_exercise_data(db, institution_id: int) -> None:
    """Idempotently seed course, exercise, and solution."""
    instructor = (await db.execute(
        select(AccountDBModel).filter(
            func.lower(AccountDBModel.email) == DEV_INSTRUCTOR["email"].lower()
        )
    )).scalar_one_or_none()
    if instructor is None:
        print("seed: no instructor account; skipping exercise data")
        return

    student = (await db.execute(
        select(AccountDBModel).filter(
            func.lower(AccountDBModel.email) == DEV_STUDENT["email"].lower()
        )
    )).scalar_one_or_none()
    if student is None:
        print("seed: no student account; skipping exercise data")
        return

    existing_course = (await db.execute(
        select(CourseDBModel).filter_by(
            title=COURSE["title"],
            instructor_id=instructor.account_id,
        )
    )).scalar_one_or_none()
    if existing_course is not None:
        print(f"seed: course '{COURSE['title']}' already exists; skipping exercise data")
        return

    difficulty = (await db.execute(
        select(DifficultyLevelDBModel).filter_by(
            name=ROBOT_EXERCISE["difficulty_level_name"]
        )
    )).scalar_one_or_none()
    if difficulty is None:
        print(f"seed: difficulty level '{ROBOT_EXERCISE['difficulty_level_name']}' not found; skipping exercise data")
        return

    simulator = (await db.execute(
        select(SimulatorDBModel).filter_by(
            name=ROBOT_SIMULATOR["name"],
            institution_id=institution_id,
        )
    )).scalar_one_or_none()
    if simulator is None:
        print(f"seed: simulator '{ROBOT_SIMULATOR['name']}' not found; skipping exercise data")
        return

    now = datetime.now(timezone.utc)

    course = CourseDBModel(
        title=COURSE["title"],
        description="A starter course for the dev environment.",
        created_at=now,
        instructor_id=instructor.account_id,
        institution_id=institution_id,
        students=[student]
    )
    db.add(course)
    await db.flush()

    exercise = ExerciseDBModel(
        course_id=course.course_id,
        title=ROBOT_EXERCISE["title"],
        programming_language=ROBOT_EXERCISE["programming_language"],
        exercise_given=ROBOT_EXERCISE["given"],
        starter_code=ROBOT_EXERCISE["starter_code"],
        unit_tests=ROBOT_EXERCISE["unit_tests"],
        proposed_solution=ROBOT_EXERCISE["proposed_solution"],
        created_at=now,
        deadline=ROBOT_EXERCISE["deadline"],
        difficulty_level_id=difficulty.difficulty_level_id,
        max_grade=ROBOT_EXERCISE["max_grade"],
        simulator_id=simulator.simulator_id,
    )
    db.add(exercise)
    await db.flush()

    solution = ExerciseSolutionDBModel(
        student_id=student.account_id,
        exercise_id=exercise.exercise_id,
        student_name=f"{student.first_name} {student.last_name}",
        submitted_on=now,
        solution_content=STUDENT_SOLUTION,
        exercise_status=ExerciseStatus.SUBMITTED,
        attempt_number=1,
    )
    db.add(solution)
    await db.commit()

    print(
        f"seed: course '{COURSE['title']}' (id={course.course_id}), "
        f"exercise '{ROBOT_EXERCISE['title']}' (id={exercise.exercise_id}), "
        f"and 1 submitted solution (id={solution.exercise_solution_id}) created"
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

async def main() -> None:
    async with SessionLocal() as db:
        if await _is_seeded(db):
            print(f"seed: '{DEV_INSTITUTION['name']}' already seeded; skipping base seed")
        else:
            await _seed_base(db)

        # Look up the real institution_id from the DB — never assume it's 1
        institution = (await db.execute(
            select(InstitutionDBModel).filter(
                func.upper(InstitutionDBModel.name) == DEV_INSTITUTION["name"].upper()
            )
        )).scalar_one_or_none()

        if institution is None:
            print("seed: institution not found after base seed — aborting")
            return

        institution_id = institution.institution_id

        await _seed_difficulty_levels(db)
        await _seed_simulator(db, institution_id)
        await _seed_exercise_data(db, institution_id)

        print("\nseed: done. Log in at http://localhost:3000")


if __name__ == "__main__":
    asyncio.run(main())