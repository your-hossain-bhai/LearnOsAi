"""ML-based prediction engine for student performance forecasting."""
from datetime import datetime, timedelta

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Attempt, LearningState


class PredictionEngine:
    """Machine learning engine for predicting student performance."""

    def __init__(self):
        """Initialize prediction models."""
        self.score_predictor = RandomForestRegressor(n_estimators=10, random_state=42)
        self.is_trained = False

    async def train_on_student_data(
        self,
        db: AsyncSession,
        student_id: int,
    ) -> None:
        """Train prediction models on student's historical data."""
        # Get historical attempts
        stmt = (
            select(Attempt)
            .where(Attempt.student_id == student_id)
            .order_by(Attempt.completed_at.asc())
        )
        result = await db.execute(stmt)
        attempts = result.scalars().all()

        if len(attempts) < 3:
            # Not enough data
            return

        # Feature engineering
        X = []
        y = []

        for i, attempt in enumerate(attempts):
            if i < 2:
                continue  # Need previous attempts for features

            prev_attempt = attempts[i - 1]
            prev_prev_attempt = attempts[i - 2]

            features = [
                prev_attempt.score,  # Previous score
                prev_prev_attempt.score,  # Score 2 attempts ago
                prev_attempt.time_taken_sec,  # Previous time
                float(i),  # Number of attempts
            ]

            X.append(features)
            y.append(attempt.score)

        if len(X) >= 3:
            try:
                X_array = np.array(X)
                y_array = np.array(y)
                self.score_predictor.fit(X_array, y_array)
                self.is_trained = True
            except Exception:
                pass

    async def predict_next_score(
        self,
        db: AsyncSession,
        student_id: int,
    ) -> float:
        """Predict the next assessment score for a student."""
        # Get recent attempts
        cutoff = datetime.utcnow() - timedelta(days=30)
        stmt = (
            select(Attempt)
            .where(
                and_(
                    Attempt.student_id == student_id,
                    Attempt.completed_at >= cutoff,
                )
            )
            .order_by(Attempt.completed_at.desc())
            .limit(5)
        )
        result = await db.execute(stmt)
        recent_attempts = result.scalars().all()

        if len(recent_attempts) < 2:
            # Not enough data, return average
            stmt = select(Attempt).where(Attempt.student_id == student_id)
            result = await db.execute(stmt)
            all_attempts = result.scalars().all()

            if all_attempts:
                return sum(a.score for a in all_attempts) / len(all_attempts)
            return 50.0

        # Make prediction
        try:
            if self.is_trained:
                latest = recent_attempts[0]
                prev = recent_attempts[1]

                features = np.array(
                    [
                        [
                            latest.score,
                            prev.score,
                            latest.time_taken_sec,
                            len(recent_attempts),
                        ]
                    ]
                )
                prediction = self.score_predictor.predict(features)[0]
                return float(np.clip(prediction, 0, 100))
        except Exception:
            pass

        # Fallback to average
        avg_score = sum(a.score for a in recent_attempts) / len(recent_attempts)
        return float(avg_score)

    async def predict_exam_readiness(
        self,
        db: AsyncSession,
        student_id: int,
        subject_id: int,
    ) -> dict:
        """Assess if student is ready for exam in a subject."""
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
            return {
                "ready": False,
                "mastery_score": 0.0,
                "confidence": 0.2,
                "recommended_prep_days": 30,
            }

        # Simple readiness calculation
        mastery = learning_state.mastery_level
        ready = mastery >= 0.75
        confidence = min(1.0, mastery + 0.1)

        # Estimate prep days needed
        if mastery < 0.5:
            prep_days = 30
        elif mastery < 0.7:
            prep_days = 14
        else:
            prep_days = 3

        return {
            "ready": ready,
            "mastery_score": mastery,
            "confidence": confidence,
            "recommended_prep_days": prep_days,
        }

    @staticmethod
    async def generate_performance_report(
        db: AsyncSession,
        student_id: int,
    ) -> dict:
        """Generate comprehensive performance report."""
        # Get all learning states
        stmt = select(LearningState).where(LearningState.student_id == student_id)
        result = await db.execute(stmt)
        learning_states = result.scalars().all()

        if not learning_states:
            return {
                "student_id": student_id,
                "overall_mastery": 0.0,
                "subjects": [],
                "strong_areas": [],
                "weak_areas": [],
                "recommendations": [],
            }

        # Calculate metrics
        overall_mastery = (
            sum(ls.mastery_level for ls in learning_states) / len(learning_states)
            if learning_states
            else 0.0
        )

        # Categorize subjects
        strong_areas = []
        weak_areas = []

        for ls in learning_states:
            subject_info = {
                "id": ls.subject_id,
                "mastery": ls.mastery_level,
                "bloom_level": ls.current_bloom_level,
                "attempts": ls.total_attempts,
            }

            if ls.mastery_level >= 0.8:
                strong_areas.append(subject_info)
            elif ls.mastery_level < 0.5:
                weak_areas.append(subject_info)

        # Generate recommendations
        recommendations = []
        if weak_areas:
            recommendations.append(
                f"Focus on {len(weak_areas)} subject(s) where you're struggling"
            )
        if overall_mastery < 0.6:
            recommendations.append("Increase study frequency and practice more assessments")
        else:
            recommendations.append("Great progress! Continue at current pace and challenge yourself")

        return {
            "student_id": student_id,
            "overall_mastery": overall_mastery,
            "strong_areas": strong_areas,
            "weak_areas": weak_areas,
            "recommendations": recommendations,
        }


# Global prediction engine instance
_prediction_engine: PredictionEngine = PredictionEngine()


def get_prediction_engine() -> PredictionEngine:
    """Get prediction engine instance."""
    return _prediction_engine
