"""Adaptive learning engine using Bloom's taxonomy and reinforcement learning principles."""
from datetime import datetime, timedelta
from typing import Optional

from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Attempt, LearningState, Subject


class AdaptiveEngine:
    """Engine for adaptive learning path recommendations based on student performance."""

    # Bloom's taxonomy levels in order
    BLOOM_LEVELS = [
        "remember",
        "understand",
        "apply",
        "analyze",
        "evaluate",
        "create",
    ]

    # Mastery threshold for progression
    MASTERY_THRESHOLD = 0.8

    # Score threshold for level progression
    SCORE_THRESHOLD = 80.0

    # Number of recent attempts to consider
    RECENT_ATTEMPTS = 3

    @staticmethod
    async def initialize_student_learning_state(
        db: AsyncSession,
        student_id: int,
        subject_id: int,
    ) -> LearningState:
        """Initialize learning state for a student-subject combination."""
        # Check if already exists
        stmt = select(LearningState).where(
            and_(
                LearningState.student_id == student_id,
                LearningState.subject_id == subject_id,
            )
        )
        result = await db.execute(stmt)
        existing = result.scalar_one_or_none()

        if existing:
            return existing

        # Create new learning state
        learning_state = LearningState(
            student_id=student_id,
            subject_id=subject_id,
            mastery_level=0.0,
            current_bloom_level="understand",
            difficulty_offset=0,
            total_attempts=0,
            total_score=0.0,
            error_patterns={},
        )
        db.add(learning_state)
        await db.commit()
        await db.refresh(learning_state)

        return learning_state

    @staticmethod
    async def update_from_attempt(
        db: AsyncSession,
        student_id: int,
        subject_id: int,
        score: float,
        time_taken_sec: int,
        response_metadata: dict,
    ) -> LearningState:
        """Update learning state based on assessment attempt."""
        # Get or create learning state
        stmt = select(LearningState).where(
            and_(
                LearningState.student_id == student_id,
                LearningState.subject_id == subject_id,
            )
        )
        result = await db.execute(stmt)
        learning_state = result.scalar_one_or_none()

        if not learning_state:
            learning_state = await AdaptiveEngine.initialize_student_learning_state(
                db, student_id, subject_id
            )

        # Update basic stats
        learning_state.total_attempts += 1
        learning_state.total_score += score
        avg_score = learning_state.total_score / learning_state.total_attempts

        # Update mastery level (simple moving average)
        learning_state.mastery_level = min(1.0, avg_score / 100.0)

        # Extract error patterns from metadata
        if "mistakes" in response_metadata:
            learning_state.error_patterns = response_metadata.get("mistakes", {})

        # Determine if student should progress to next Bloom level
        await AdaptiveEngine._evaluate_bloom_progression(
            db, learning_state, student_id, subject_id
        )

        learning_state.last_updated = datetime.utcnow()
        await db.commit()
        await db.refresh(learning_state)

        return learning_state

    @staticmethod
    async def _evaluate_bloom_progression(
        db: AsyncSession,
        learning_state: LearningState,
        student_id: int,
        subject_id: int,
    ) -> None:
        """Evaluate whether student should progress to next Bloom level."""
        # Get recent attempts
        stmt = (
            select(Attempt)
            .where(Attempt.student_id == student_id)
            .order_by(Attempt.completed_at.desc())
            .limit(AdaptiveEngine.RECENT_ATTEMPTS)
        )
        result = await db.execute(stmt)
        recent_attempts = result.scalars().all()

        if len(recent_attempts) < AdaptiveEngine.RECENT_ATTEMPTS:
            return  # Not enough data

        # Calculate average score of recent attempts
        recent_scores = [attempt.score for attempt in recent_attempts]
        avg_recent_score = sum(recent_scores) / len(recent_scores)

        current_level_idx = AdaptiveEngine.BLOOM_LEVELS.index(learning_state.current_bloom_level)

        # Progression rules
        if (
            avg_recent_score >= AdaptiveEngine.SCORE_THRESHOLD
            and current_level_idx < len(AdaptiveEngine.BLOOM_LEVELS) - 1
        ):
            # Progress to next level
            next_level = AdaptiveEngine.BLOOM_LEVELS[current_level_idx + 1]
            learning_state.current_bloom_level = next_level
            learning_state.difficulty_offset = min(
                learning_state.difficulty_offset + 1, 5
            )  # Max +5

        elif avg_recent_score < 50.0 and current_level_idx > 0:
            # Regress to previous level
            prev_level = AdaptiveEngine.BLOOM_LEVELS[current_level_idx - 1]
            learning_state.current_bloom_level = prev_level
            learning_state.difficulty_offset = max(learning_state.difficulty_offset - 1, -5)

    @staticmethod
    async def get_next_lesson(
        db: AsyncSession,
        student_id: int,
        subject_id: int,
    ) -> Optional[dict]:
        """Get the next recommended lesson for a student."""
        from app.models import Lesson

        # Get learning state
        stmt = select(LearningState).where(
            and_(
                LearningState.student_id == student_id,
                LearningState.subject_id == subject_id,
            )
        )
        result = await db.execute(stmt)
        learning_state = result.scalar_one_or_none()

        if not learning_state:
            # Initialize and recommend beginner lesson
            learning_state = await AdaptiveEngine.initialize_student_learning_state(
                db, student_id, subject_id
            )

        # Find lessons at the appropriate Bloom level
        # Prefer lessons slightly above current level for challenge
        target_bloom = learning_state.current_bloom_level

        # Try current level first, then next level
        for bloom_level in [target_bloom, "apply" if target_bloom == "understand" else target_bloom]:
            stmt = (
                select(Lesson)
                .where(
                    and_(
                        Lesson.subject_id == subject_id,
                        Lesson.bloom_level == bloom_level,
                    )
                )
                .order_by(Lesson.difficulty.asc())
                .limit(5)
            )
            result = await db.execute(stmt)
            lessons = result.scalars().all()

            if lessons:
                # Return the first available lesson
                lesson = lessons[0]
                return {
                    "id": lesson.id,
                    "title": lesson.title,
                    "title_bn": lesson.title_bn,
                    "description": lesson.description,
                    "bloom_level": lesson.bloom_level,
                    "difficulty": lesson.difficulty,
                    "estimated_duration_min": lesson.estimated_duration_min,
                }

        return None

    @staticmethod
    def calculate_difficulty_rating(
        current_score: float,
        avg_historical_score: float,
        time_taken_sec: int,
        estimated_duration_sec: int,
    ) -> int:
        """Calculate difficulty rating (1-10) for a lesson."""
        # If score is lower than historical, item is harder
        difficulty = 5  # Base difficulty

        if current_score < 50:
            difficulty += 3
        elif current_score < avg_historical_score - 10:
            difficulty += 2
        elif current_score > avg_historical_score + 20:
            difficulty -= 2

        # Time consideration
        if estimated_duration_sec > 0:
            ratio = time_taken_sec / estimated_duration_sec
            if ratio > 1.5:
                difficulty += 1
            elif ratio < 0.5:
                difficulty -= 1

        return max(1, min(10, difficulty))

    @staticmethod
    async def get_weak_topics(
        db: AsyncSession,
        student_id: int,
        num_weeks: int = 4,
    ) -> list[str]:
        """Identify weak topics based on recent performance."""
        # Get attempts from past N weeks
        cutoff_date = datetime.utcnow() - timedelta(weeks=num_weeks)

        stmt = (
            select(Attempt)
            .where(
                and_(
                    Attempt.student_id == student_id,
                    Attempt.completed_at >= cutoff_date,
                )
            )
            .order_by(Attempt.completed_at.desc())
        )
        result = await db.execute(stmt)
        attempts = result.scalars().all()

        # Group by subject and calculate average
        subject_scores = {}
        for attempt in attempts:
            subject_id = attempt.assessment.subject_id if attempt.assessment else None
            if subject_id:
                if subject_id not in subject_scores:
                    subject_scores[subject_id] = []
                subject_scores[subject_id].append(attempt.score)

        # Find weak subjects (average < 70%)
        weak_topics = []
        for subject_id, scores in subject_scores.items():
            if scores:
                avg_score = sum(scores) / len(scores)
                if avg_score < 70:
                    # Get subject name
                    stmt = select(Subject).where(Subject.id == subject_id)
                    result = await db.execute(stmt)
                    subject = result.scalar_one_or_none()
                    if subject:
                        weak_topics.append(subject.name)

        return weak_topics

    @staticmethod
    async def calculate_engagement_score(
        db: AsyncSession,
        student_id: int,
        num_weeks: int = 1,
    ) -> float:
        """Calculate student engagement score (0-1)."""
        # Get attempts from past N weeks
        cutoff_date = datetime.utcnow() - timedelta(weeks=num_weeks)

        stmt = select(Attempt).where(
            and_(
                Attempt.student_id == student_id,
                Attempt.completed_at >= cutoff_date,
            )
        )
        result = await db.execute(stmt)
        attempts = result.scalars().all()

        # Engagement based on attempt frequency
        # 5+ attempts in a week = high engagement
        engagement_score = min(1.0, len(attempts) / 10.0)

        # Bonus for consistency (attempts spread across days)
        if len(attempts) > 0:
            days_active = len(set(attempt.completed_at.date() for attempt in attempts))
            daily_diversity = min(1.0, days_active / 7.0)
            engagement_score = (engagement_score + daily_diversity) / 2

        return engagement_score

    @staticmethod
    async def predict_dropout_risk(
        db: AsyncSession,
        student_id: int,
    ) -> float:
        """Predict dropout risk (0-1) based on recent behavior."""
        # Get learning states for all subjects
        stmt = select(LearningState).where(LearningState.student_id == student_id)
        result = await db.execute(stmt)
        learning_states = result.scalars().all()

        if not learning_states:
            return 0.5  # Unknown risk

        # Risk factors
        risk_score = 0.0

        for state in learning_states:
            # Low mastery increases risk
            if state.mastery_level < 0.4:
                risk_score += 0.3

            # Many failures increase risk
            if state.total_attempts > 0:
                pass_rate = (state.total_score / state.total_attempts) / 100
                if pass_rate < 0.5:
                    risk_score += 0.3

        # Average across subjects
        if learning_states:
            risk_score = risk_score / len(learning_states)

        # Recent inactivity increases risk
        engagement = await AdaptiveEngine.calculate_engagement_score(db, student_id, num_weeks=2)
        if engagement < 0.2:
            risk_score += 0.4

        return min(1.0, risk_score)
