"""Assessment and attempt endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.deps import get_current_user
from app.models import Assessment, Attempt
from app.schemas import (
    AssessmentRequest,
    AssessmentResponse,
    AttemptRequest,
    AttemptResponse,
)
from app.services.adaptive_engine import AdaptiveEngine

router = APIRouter(prefix="/assessments", tags=["assessments"])


@router.post("", response_model=AssessmentResponse)
async def create_assessment(
    request: AssessmentRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> AssessmentResponse:
    """Create a new assessment (teacher only)."""
    if current_user.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can create assessments")

    assessment = Assessment(**request.model_dump())
    db.add(assessment)
    await db.commit()
    await db.refresh(assessment)

    return AssessmentResponse.model_validate(assessment)


@router.get("/{assessment_id}", response_model=AssessmentResponse)
async def get_assessment(
    assessment_id: int,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> AssessmentResponse:
    """Get assessment details."""
    stmt = select(Assessment).where(Assessment.id == assessment_id)
    result = await db.execute(stmt)
    assessment = result.scalar_one_or_none()

    if not assessment:
        raise HTTPException(status_code=404, detail="Assessment not found")

    # Check access
    if current_user.get("role") == "student" and assessment.student_id != current_user["user_id"]:
        raise HTTPException(status_code=403, detail="Access denied")

    return AssessmentResponse.model_validate(assessment)


@router.post("/{assessment_id}/attempts", response_model=AttemptResponse)
async def submit_attempt(
    assessment_id: int,
    request: AttemptRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> AttemptResponse:
    """Submit an assessment attempt."""
    # Get assessment
    stmt = select(Assessment).where(Assessment.id == assessment_id)
    result = await db.execute(stmt)
    assessment = result.scalar_one_or_none()

    if not assessment:
        raise HTTPException(status_code=404, detail="Assessment not found")

    # Create attempt
    attempt = Attempt(
        assessment_id=assessment_id,
        student_id=current_user["user_id"],
        score=request.score,
        max_score=request.max_score,
        time_taken_sec=request.time_taken_sec,
        response_metadata=request.response_metadata,
    )

    db.add(attempt)
    await db.flush()

    # Update learning state
    if assessment.subject_id:
        await AdaptiveEngine.update_from_attempt(
            db,
            current_user["user_id"],
            assessment.subject_id,
            request.score,
            request.time_taken_sec,
            request.response_metadata,
        )

    # Update assessment status
    assessment.status = "completed"

    await db.commit()
    await db.refresh(attempt)

    return AttemptResponse.model_validate(attempt)


@router.get("/{assessment_id}/attempts", response_model=list[AttemptResponse])
async def list_attempts(
    assessment_id: int,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[AttemptResponse]:
    """Get all attempts for an assessment."""
    stmt = select(Attempt).where(Attempt.assessment_id == assessment_id)
    result = await db.execute(stmt)
    attempts = result.scalars().all()

    return [AttemptResponse.model_validate(attempt) for attempt in attempts]
