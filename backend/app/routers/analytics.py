"""Analytics and performance endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.deps import get_current_user, get_student_only
from app.models import Attempt, LearningState
from app.schemas import (
    AnalyticsMetrics,
    AnalyticsResponse,
)
from app.services.adaptive_engine import AdaptiveEngine
from app.services.prediction_engine import get_prediction_engine

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/student/{student_id}", response_model=AnalyticsResponse)
async def get_student_analytics(
    student_id: int,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> AnalyticsResponse:
    """Get analytics for a student."""
    # Check access
    if current_user["role"] == "student" and current_user["user_id"] != student_id:
        raise HTTPException(status_code=403, detail="Access denied")

    # Get all learning states
    stmt = select(LearningState).where(LearningState.student_id == student_id)
    result = await db.execute(stmt)
    learning_states = result.scalars().all()

    # Build metrics
    mastery_by_subject = {}
    for ls in learning_states:
        mastery_by_subject[f"subject_{ls.subject_id}"] = ls.mastery_level

    # Get weak topics
    weak_topics = await AdaptiveEngine.get_weak_topics(db, student_id)

    # Get strong topics
    strong_topics = []
    for ls in learning_states:
        if ls.mastery_level >= 0.8:
            strong_topics.append(f"subject_{ls.subject_id}")

    # Get engagement score
    engagement = await AdaptiveEngine.calculate_engagement_score(db, student_id)

    # Get dropout risk
    dropout_risk = await AdaptiveEngine.predict_dropout_risk(db, student_id)

    # Predict next score
    prediction_engine = get_prediction_engine()
    try:
        await prediction_engine.train_on_student_data(db, student_id)
    except Exception:
        pass
    predicted_score = await prediction_engine.predict_next_score(db, student_id)

    # Get attempt stats
    stmt = select(Attempt).where(Attempt.student_id == student_id)
    result = await db.execute(stmt)
    attempts = result.scalars().all()

    total_attempts = len(attempts)
    average_score = (sum(a.score for a in attempts) / len(attempts)) if attempts else 0.0
    time_spent_min = sum(a.time_taken_sec for a in attempts) // 60 if attempts else 0

    metrics = AnalyticsMetrics(
        mastery_by_subject=mastery_by_subject,
        bloom_progression=[ls.current_bloom_level for ls in learning_states],
        weekly_improvement=5.0,  # Simplified calculation
        total_attempts=total_attempts,
        average_score=average_score,
        time_spent_min=time_spent_min,
        engagement_score=engagement,
        dropout_risk=dropout_risk,
        predicted_next_score=predicted_score,
    )

    recommendations = []
    if dropout_risk > 0.7:
        recommendations.append("You seem less engaged. Try a study session today!")
    if weak_topics:
        recommendations.append(f"Focus on {weak_topics[0]} - you struggled here recently")
    if engagement > 0.8:
        recommendations.append("Great engagement! Keep up the momentum!")

    return AnalyticsResponse(
        student_id=student_id,
        metrics=metrics,
        weak_topics=weak_topics,
        strong_topics=strong_topics,
        recommendations=recommendations,
    )


@router.get("/class", response_model=list[dict])
async def get_class_analytics(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[dict]:
    """Get aggregated class analytics (teacher only)."""
    if current_user["role"] != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can access class analytics")

    # Placeholder - would need to implement class-student relationship
    return [
        {
            "subject": "Math",
            "avg_mastery": 0.65,
            "weak_topics": ["Algebra", "Geometry"],
            "student_count": 25,
        }
    ]


@router.get("/summary", response_model=dict)
async def get_analytics_summary(
    current_user: dict = Depends(get_student_only),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Get quick analytics summary for dashboard."""
    student_id = current_user["user_id"]

    # Get learning states
    stmt = select(LearningState).where(LearningState.student_id == student_id)
    result = await db.execute(stmt)
    learning_states = result.scalars().all()

    overall_mastery = (
        sum(ls.mastery_level for ls in learning_states) / len(learning_states)
        if learning_states
        else 0.0
    )

    # Get recent attempts
    stmt = (
        select(Attempt)
        .where(Attempt.student_id == student_id)
        .order_by(Attempt.completed_at.desc())
        .limit(10)
    )
    result = await db.execute(stmt)
    recent_attempts = result.scalars().all()

    recent_avg = (
        sum(a.score for a in recent_attempts) / len(recent_attempts)
        if recent_attempts
        else 0.0
    )

    engagement = await AdaptiveEngine.calculate_engagement_score(db, student_id)

    return {
        "overall_mastery": overall_mastery,
        "recent_average": recent_avg,
        "engagement_score": engagement,
        "subjects_studied": len(learning_states),
        "total_attempts": sum(ls.total_attempts for ls in learning_states),
    }
