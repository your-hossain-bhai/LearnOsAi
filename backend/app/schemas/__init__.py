"""Pydantic schemas for request/response validation."""
from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, EmailStr, Field


# Auth Schemas
class UserRegisterRequest(BaseModel):
    """User registration request."""

    name: str = Field(..., min_length=2, max_length=255)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=255)
    role: str = Field(default="student", pattern="^(student|parent|teacher)$")
    language_pref: str = Field(default="en", pattern="^(en|bn)$")


class UserLoginRequest(BaseModel):
    """User login request."""

    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """User response schema."""

    id: int
    name: str
    email: str
    role: str
    language_pref: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    """JWT token response."""

    access_token: str
    token_type: str
    user: UserResponse


# Profile Schemas
class StudentProfileRequest(BaseModel):
    """Student profile creation/update."""

    grade_level: int = Field(default=9, ge=1, le=12)
    target_exam: str = Field(default="JSC", max_length=100)
    learning_speed: str = Field(default="medium", pattern="^(slow|medium|fast)$")
    preferred_language: str = Field(default="en", pattern="^(en|bn)$")


class StudentProfileResponse(BaseModel):
    """Student profile response."""

    id: int
    user_id: int
    grade_level: int
    target_exam: str
    learning_speed: str
    preferred_language: str

    class Config:
        from_attributes = True


# Subject Schemas
class SubjectResponse(BaseModel):
    """Subject response."""

    id: int
    name: str
    name_bn: str
    nctb_code: str
    description: str

    class Config:
        from_attributes = True


# Lesson Schemas
class LessonRequest(BaseModel):
    """Lesson creation/update."""

    subject_id: int
    title: str = Field(..., max_length=255)
    title_bn: Optional[str] = None
    description: str = ""
    description_bn: Optional[str] = None
    bloom_level: str = Field(default="understand")
    difficulty: int = Field(default=1, ge=1, le=10)
    content_reference: str = ""
    estimated_duration_min: int = Field(default=15, ge=5)


class LessonResponse(BaseModel):
    """Lesson response."""

    id: int
    subject_id: int
    title: str
    title_bn: str
    description: str
    bloom_level: str
    difficulty: int
    estimated_duration_min: int
    created_at: datetime

    class Config:
        from_attributes = True


# Assessment Schemas
class AssessmentRequest(BaseModel):
    """Assessment creation."""

    student_id: int
    subject_id: int
    lesson_id: Optional[int] = None
    assessment_type: str = Field(default="practice", pattern="^(diagnostic|practice|exam)$")
    due_date: Optional[datetime] = None


class AssessmentResponse(BaseModel):
    """Assessment response."""

    id: int
    student_id: int
    subject_id: int
    lesson_id: Optional[int]
    assessment_type: str
    status: str
    assigned_at: datetime

    class Config:
        from_attributes = True


class AttemptRequest(BaseModel):
    """Assessment attempt submission."""

    assessment_id: int
    score: float = Field(ge=0.0, le=100.0)
    time_taken_sec: int = Field(ge=0)
    response_metadata: dict = Field(default_factory=dict)


class AttemptResponse(BaseModel):
    """Attempt response."""

    id: int
    assessment_id: int
    student_id: int
    score: float
    max_score: float
    time_taken_sec: int
    completed_at: datetime

    class Config:
        from_attributes = True


# Learning State Schemas
class LearningStateResponse(BaseModel):
    """Learning state response."""

    id: int
    student_id: int
    subject_id: int
    mastery_level: float
    current_bloom_level: str
    difficulty_offset: int
    total_attempts: int

    class Config:
        from_attributes = True


# Tutor Schemas
class TutorMessageRequest(BaseModel):
    """Tutor chat message."""

    message: str = Field(..., min_length=1, max_length=2000)
    subject_id: Optional[int] = None
    language: str = Field(default="en", pattern="^(en|bn)$")


class TutorMessageResponse(BaseModel):
    """Tutor response."""

    id: int
    student_id: int
    role: str
    content: str
    language: str
    created_at: datetime

    class Config:
        from_attributes = True


class TutorChatSession(BaseModel):
    """Tutor chat session with messages."""

    messages: list[TutorMessageResponse]
    context: str = ""
    suggested_next_action: str = ""


# Analytics Schemas
class AnalyticsMetrics(BaseModel):
    """Student analytics metrics."""

    mastery_by_subject: dict[str, float] = Field(default_factory=dict)
    bloom_progression: list[str] = Field(default_factory=list)
    weekly_improvement: float = 0.0
    total_attempts: int = 0
    average_score: float = 0.0
    time_spent_min: int = 0
    engagement_score: float = 0.0
    dropout_risk: float = 0.0
    predicted_next_score: float = 0.0


class AnalyticsResponse(BaseModel):
    """Analytics response."""

    student_id: int
    metrics: AnalyticsMetrics
    weak_topics: list[str] = Field(default_factory=list)
    strong_topics: list[str] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)

    class Config:
        from_attributes = True


# Teacher Schemas
class LessonPlanRequest(BaseModel):
    """Lesson plan generation request."""

    grade_level: int = Field(ge=1, le=12)
    subject: str
    topic: str
    duration_min: int = Field(default=45, ge=15)
    target_bloom_level: Optional[str] = None


class LessonPlanResponse(BaseModel):
    """Generated lesson plan."""

    title: str
    objectives: list[str]
    activities: list[dict[str, Any]]
    homework: list[str]
    resources: list[str]
    bloom_levels_covered: list[str]


class QuizGenerationRequest(BaseModel):
    """Quiz generation request."""

    subject_id: int
    topic: str
    num_questions: int = Field(default=10, ge=1, le=50)
    bloom_levels: list[str] = Field(default_factory=list)
    language: str = Field(default="en", pattern="^(en|bn)$")


class QuizQuestion(BaseModel):
    """Generated quiz question."""

    question: str
    options: list[str] = Field(default_factory=list)
    correct_answer: str
    explanation: str
    bloom_level: str


class QuizResponse(BaseModel):
    """Generated quiz."""

    title: str
    questions: list[QuizQuestion]
    duration_min: int


# Offline Sync Schemas
class OfflineAttemptSync(BaseModel):
    """Offline attempt to sync."""

    assessment_id: int
    score: float
    time_taken_sec: int
    response_metadata: dict = Field(default_factory=dict)
    completed_at: datetime


class OfflineSyncRequest(BaseModel):
    """Batch offline sync request."""

    attempts: list[OfflineAttemptSync] = Field(default_factory=list)
    profile_updates: dict = Field(default_factory=dict)


class OfflineSyncResponse(BaseModel):
    """Offline sync response."""

    synced_count: int
    errors: list[str] = Field(default_factory=list)
    updated_learning_state: Optional[LearningStateResponse] = None
