"""Student profile endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.deps import get_current_user, get_student_only
from app.models import StudentProfile
from app.schemas import StudentProfileRequest, StudentProfileResponse

router = APIRouter(prefix="/profiles", tags=["profiles"])


@router.get("/student", response_model=StudentProfileResponse)
async def get_student_profile(
    current_user: dict = Depends(get_student_only),
    db: AsyncSession = Depends(get_db),
) -> StudentProfileResponse:
    """Get current student's profile."""
    stmt = select(StudentProfile).where(StudentProfile.user_id == current_user["user_id"])
    result = await db.execute(stmt)
    profile = result.scalar_one_or_none()

    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    return StudentProfileResponse.model_validate(profile)


@router.put("/student", response_model=StudentProfileResponse)
async def update_student_profile(
    request: StudentProfileRequest,
    current_user: dict = Depends(get_student_only),
    db: AsyncSession = Depends(get_db),
) -> StudentProfileResponse:
    """Update student profile."""
    stmt = select(StudentProfile).where(StudentProfile.user_id == current_user["user_id"])
    result = await db.execute(stmt)
    profile = result.scalar_one_or_none()

    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    # Update fields
    profile.grade_level = request.grade_level
    profile.target_exam = request.target_exam
    profile.learning_speed = request.learning_speed
    profile.preferred_language = request.preferred_language

    await db.commit()
    await db.refresh(profile)

    return StudentProfileResponse.model_validate(profile)
