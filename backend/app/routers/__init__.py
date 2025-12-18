"""Package initialization for routers."""
from app.routers import analytics, assessments, auth, lessons, offline_sync, profiles, teacher, tutor

__all__ = [
    "auth",
    "profiles",
    "lessons",
    "assessments",
    "tutor",
    "analytics",
    "teacher",
    "offline_sync",
]
