from enum import Enum


class Permission(str, Enum):
    # Admininistration
    MANAGE_USERS = "MANAGE_USERS"
    MANAGE_ROLES = "MANAGE_ROLES"
    MANAGE_COURSES = "MANAGE_COURSES"
    CONFIGURE_AI_TUTOR = "CONFIGURE_AI_TUTOR"

    # Authoring
    AUTHOR_COURSE = "AUTHOR_COURSE"
    AUTHOR_SIMULATOR = "AUTHOR_SIMULATOR"
    GRADE_SUBMISSIONS = "GRADE_SUBMISSIONS"

    # Studying
    TAKE_COURSE = "TAKE_COURSE"
    SUBMIT_EXERCISE = "SUBMIT_EXERCISE"
    REQUEST_HINT = "REQUEST_HINT"


class PermissionCategories:

    _MAP: dict[Permission, str] = {
        Permission.MANAGE_USERS: "Administration",
        Permission.MANAGE_ROLES: "Administration",
        Permission.MANAGE_COURSES: "Administration",
        Permission.CONFIGURE_AI_TUTOR: "Administration",
        Permission.AUTHOR_COURSE: "Authoring",
        Permission.AUTHOR_SIMULATOR: "Authoring",
        Permission.GRADE_SUBMISSIONS: "Authoring",
        Permission.TAKE_COURSE: "Studying",
        Permission.SUBMIT_EXERCISE: "Studying",
        Permission.REQUEST_HINT: "Studying",
    }

    _ORDER: list[str] = ["Administration", "Authoring", "Studying"]


    @staticmethod
    def category_of(permission: Permission) -> str:
        return PermissionCategories._MAP[permission]


    @staticmethod
    def permissions_of(category: str) -> list[Permission]:
        return [p for p, c in PermissionCategories._MAP.items() if c == category]

    @staticmethod
    def grouped() -> list[tuple[str, list[Permission]]]:
        groups: dict[str, list[Permission]] = {
            cat: [] for cat in PermissionCategories._ORDER
        }
        for permission, category in PermissionCategories._MAP.items():
            groups[category].append(permission)
        return [(cat, groups[cat]) for cat in PermissionCategories._ORDER]
