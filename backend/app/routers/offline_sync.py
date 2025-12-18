"""Offline synchronization endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.deps import get_current_user, get_student_only
from app.models import Assessment, Attempt
from app.schemas import OfflineSyncRequest, OfflineSyncResponse
from app.services.adaptive_engine import AdaptiveEngine

router = APIRouter(prefix="/offline-sync", tags=["offline"])


@router.post("/batch", response_model=OfflineSyncResponse)
async def sync_offline_data(
    request: OfflineSyncRequest,
    current_user: dict = Depends(get_student_only),
    db: AsyncSession = Depends(get_db),
) -> OfflineSyncResponse:
    """Sync offline attempts when back online."""
    synced_count = 0
    errors = []

    # Process attempts
    for attempt_data in request.attempts:
        try:
            # Get assessment
            from sqlalchemy import select

            stmt = select(Assessment).where(Assessment.id == attempt_data.assessment_id)
            result = await db.execute(stmt)
            assessment = result.scalar_one_or_none()

            if not assessment:
                errors.append(f"Assessment {attempt_data.assessment_id} not found")
                continue

            # Create attempt
            attempt = Attempt(
                assessment_id=attempt_data.assessment_id,
                student_id=current_user["user_id"],
                score=attempt_data.score,
                max_score=100.0,
                time_taken_sec=attempt_data.time_taken_sec,
                response_metadata=attempt_data.response_metadata,
                completed_at=attempt_data.completed_at,
            )

            db.add(attempt)
            await db.flush()

            # Update learning state
            if assessment.subject_id:
                await AdaptiveEngine.update_from_attempt(
                    db,
                    current_user["user_id"],
                    assessment.subject_id,
                    attempt_data.score,
                    attempt_data.time_taken_sec,
                    attempt_data.response_metadata,
                )

            synced_count += 1

        except Exception as e:
            errors.append(str(e))

    # Get updated learning state
    from app.models import LearningState
    from sqlalchemy import and_, select

    updated_state = None
    if request.attempts:
        # Get first subject from attempts
        stmt = select(Assessment).where(
            Assessment.id == request.attempts[0].assessment_id
        )
        result = await db.execute(stmt)
        assessment = result.scalar_one_or_none()

        if assessment:
            stmt = select(LearningState).where(
                and_(
                    LearningState.student_id == current_user["user_id"],
                    LearningState.subject_id == assessment.subject_id,
                )
            )
            result = await db.execute(stmt)
            updated_state_obj = result.scalar_one_or_none()

            if updated_state_obj:
                from app.schemas import LearningStateResponse

                updated_state = LearningStateResponse.model_validate(updated_state_obj)

    await db.commit()

    return OfflineSyncResponse(
        synced_count=synced_count,
        errors=errors,
        updated_learning_state=updated_state,
    )


@router.get("/status")
async def get_sync_status(
    current_user: dict = Depends(get_student_only),
) -> dict:
    """Get offline sync status."""
    return {
        "online": True,
        "pending_syncs": 0,
        "last_sync": "2025-01-15T10:30:00Z",
    }
