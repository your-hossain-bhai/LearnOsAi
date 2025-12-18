"""Lesson endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.deps import get_current_user
from app.models import Lesson, Subject
from app.schemas import LessonRequest, LessonResponse

router = APIRouter(prefix="/lessons", tags=["lessons"])


@router.get("", response_model=list[LessonResponse])
async def list_lessons(
    subject_id: int | None = None,
    bloom_level: str | None = None,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[LessonResponse]:
    """List lessons, optionally filtered by subject and Bloom level."""
    stmt = select(Lesson)

    if subject_id:
        stmt = stmt.where(Lesson.subject_id == subject_id)

    if bloom_level:
        stmt = stmt.where(Lesson.bloom_level == bloom_level)

    result = await db.execute(stmt)
    lessons = result.scalars().all()

    return [LessonResponse.model_validate(lesson) for lesson in lessons]


@router.get("/{lesson_id}", response_model=LessonResponse)
async def get_lesson(
    lesson_id: int,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> LessonResponse:
    """Get a specific lesson."""
    stmt = select(Lesson).where(Lesson.id == lesson_id)
    result = await db.execute(stmt)
    lesson = result.scalar_one_or_none()

    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")

    return LessonResponse.model_validate(lesson)


@router.post("", response_model=LessonResponse)
async def create_lesson(
    request: LessonRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> LessonResponse:
    """Create a new lesson (teacher only)."""
    if current_user.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can create lessons")

    # Verify subject exists
    stmt = select(Subject).where(Subject.id == request.subject_id)
    result = await db.execute(stmt)
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Subject not found")

    lesson = Lesson(**request.model_dump())
    db.add(lesson)
    await db.commit()
    await db.refresh(lesson)

    return LessonResponse.model_validate(lesson)


@router.get("/next", response_model=LessonResponse | None)
async def get_next_lesson(
    subject_id: int,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> LessonResponse | None:
    """Get next recommended lesson based on adaptive engine."""
    from app.services.adaptive_engine import AdaptiveEngine

    lesson_data = await AdaptiveEngine.get_next_lesson(
        db, current_user["user_id"], subject_id
    )

    if not lesson_data:
        return None

    return LessonResponse(**lesson_data)
