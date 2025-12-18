"""Teacher co-pilot and tools endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.deps import get_current_user, get_teacher_only
from app.schemas import (
    LessonPlanRequest,
    LessonPlanResponse,
    QuizGenerationRequest,
    QuizResponse,
)
from app.services.llm_client import get_llm_client

router = APIRouter(prefix="/teacher", tags=["teacher"])


@router.post("/lesson-plan", response_model=LessonPlanResponse)
async def generate_lesson_plan(
    request: LessonPlanRequest,
    current_user: dict = Depends(get_teacher_only),
    db: AsyncSession = Depends(get_db),
) -> LessonPlanResponse:
    """Generate a lesson plan using AI."""
    llm = await get_llm_client()

    lesson_plan_dict = await llm.generate_lesson_plan(
        request.grade_level,
        request.subject,
        request.topic,
        request.duration_min,
    )

    return LessonPlanResponse(**lesson_plan_dict)


@router.post("/quiz", response_model=QuizResponse)
async def generate_quiz(
    request: QuizGenerationRequest,
    current_user: dict = Depends(get_teacher_only),
    db: AsyncSession = Depends(get_db),
) -> QuizResponse:
    """Generate quiz questions using AI."""
    llm = await get_llm_client()

    questions = await llm.generate_quiz(
        request.subject_id,
        request.topic,
        request.num_questions,
        request.bloom_levels,
        request.language,
    )

    return QuizResponse(
        title=f"Quiz: {request.topic}",
        questions=questions,
        duration_min=request.num_questions * 3,  # Estimate: 3 min per question
    )


@router.get("/class-analytics")
async def get_class_analytics(
    current_user: dict = Depends(get_teacher_only),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Get class analytics for teacher."""
    return {
        "total_students": 25,
        "avg_mastery": 0.65,
        "weak_topics": ["Quadratic equations", "Photosynthesis"],
        "dropout_risk_students": 5,
        "week_engagement": 0.75,
    }
