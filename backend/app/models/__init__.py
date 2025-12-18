"""SQLAlchemy ORM models for LearnOS AI."""
from datetime import datetime
from typing import Optional

from sqlalchemy import (
    JSON,
    Boolean,
    Column,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    """User model for students, parents, and teachers."""

    __tablename__ = "users"
    __allow_unmapped__ = True

    id: int = Column(Integer, primary_key=True, index=True)
    name: str = Column(String(255), nullable=False)
    email: str = Column(String(255), unique=True, index=True)
    password_hash: str = Column(String(255), nullable=False)
    role: str = Column(String(50), nullable=False, default="student")
    language_pref: str = Column(String(10), default="en")
    is_active: bool = Column(Boolean, default=True)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
    updated_at: datetime = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    student_profile: Optional["StudentProfile"] = relationship(
        "StudentProfile", back_populates="user", uselist=False
    )
    parent_profile: Optional["ParentProfile"] = relationship(
        "ParentProfile", back_populates="user", uselist=False
    )
    teacher_profile: Optional["TeacherProfile"] = relationship(
        "TeacherProfile", back_populates="user", uselist=False
    )
    assessments: "list[Assessment]" = relationship("Assessment", back_populates="student")
    attempts: "list[Attempt]" = relationship("Attempt", back_populates="student")
    learning_states: "list[LearningState]" = relationship(
        "LearningState", back_populates="student"
    )
    analytics_snapshots: "list[AnalyticsSnapshot]" = relationship(
        "AnalyticsSnapshot", back_populates="student"
    )
    teacher_tool_configs: "list[TeacherToolConfig]" = relationship(
        "TeacherToolConfig", back_populates="teacher"
    )

    __table_args__ = (
        Index("idx_user_email", email),
        Index("idx_user_role", role),
    )


class StudentProfile(Base):
    """Student profile with learning preferences and targets."""

    __tablename__ = "student_profiles"

    id: int = Column(Integer, primary_key=True, index=True)
    user_id: int = Column(Integer, ForeignKey("users.id"), unique=True)
    grade_level: int = Column(Integer, default=9)
    target_exam: str = Column(String(100), default="JSC")
    learning_speed: str = Column(String(20), default="medium")
    preferred_language: str = Column(String(10), default="en")
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
    updated_at: datetime = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user: Optional[User] = relationship("User", back_populates="student_profile")

    __table_args__ = (Index("idx_student_grade", "grade_level"),)


class ParentProfile(Base):
    """Parent profile with child relationships."""

    __tablename__ = "parent_profiles"

    id: int = Column(Integer, primary_key=True, index=True)
    user_id: int = Column(Integer, ForeignKey("users.id"), unique=True)
    children_ids: str = Column(Text, default="")
    notification_pref: str = Column(String(50), default="weekly")
    created_at: datetime = Column(DateTime, default=datetime.utcnow)

    user: Optional[User] = relationship("User", back_populates="parent_profile")


class TeacherProfile(Base):
    """Teacher profile with class and subject info."""

    __tablename__ = "teacher_profiles"

    id: int = Column(Integer, primary_key=True, index=True)
    user_id: int = Column(Integer, ForeignKey("users.id"), unique=True)
    subjects: str = Column(Text, default="")
    default_grade_level: int = Column(Integer, default=9)
    school_name: str = Column(String(255), default="")
    created_at: datetime = Column(DateTime, default=datetime.utcnow)

    user: Optional[User] = relationship("User", back_populates="teacher_profile")


class Subject(Base):
    """Academic subjects aligned with NCTB curriculum."""

    __tablename__ = "subjects"

    id: int = Column(Integer, primary_key=True, index=True)
    name: str = Column(String(100), unique=True, nullable=False)
    name_bn: str = Column(String(100), default="")
    nctb_code: str = Column(String(20), unique=True)
    description: str = Column(Text, default="")
    created_at: datetime = Column(DateTime, default=datetime.utcnow)

    lessons: "list[Lesson]" = relationship("Lesson", back_populates="subject")
    learning_states: "list[LearningState]" = relationship(
        "LearningState", back_populates="subject"
    )

    __table_args__ = (Index("idx_subject_name", "name"),)


class Lesson(Base):
    """Learning lessons aligned with Bloom's taxonomy."""

    __tablename__ = "lessons"

    id: int = Column(Integer, primary_key=True, index=True)
    subject_id: int = Column(Integer, ForeignKey("subjects.id"))
    title: str = Column(String(255), nullable=False)
    title_bn: str = Column(String(255), default="")
    description: str = Column(Text, default="")
    description_bn: str = Column(Text, default="")
    bloom_level: str = Column(String(50), default="understand")
    difficulty: int = Column(Integer, default=1)
    content_reference: str = Column(Text, default="")
    qdrant_doc_id: str = Column(String(100), default="")
    estimated_duration_min: int = Column(Integer, default=15)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)

    subject: Optional[Subject] = relationship("Subject", back_populates="lessons")
    assessments: "list[Assessment]" = relationship("Assessment", back_populates="lesson")

    __table_args__ = (
        Index("idx_lesson_subject", "subject_id"),
        Index("idx_lesson_bloom", "bloom_level"),
    )


class Assessment(Base):
    """Assessments and quizzes assigned to students."""

    __tablename__ = "assessments"

    id: int = Column(Integer, primary_key=True, index=True)
    student_id: int = Column(Integer, ForeignKey("users.id"))
    subject_id: int = Column(Integer, ForeignKey("subjects.id"))
    lesson_id: Optional[int] = Column(Integer, ForeignKey("lessons.id"))
    assessment_type: str = Column(String(50), default="practice")
    assigned_at: datetime = Column(DateTime, default=datetime.utcnow)
    due_date: Optional[datetime] = Column(DateTime, nullable=True)
    status: str = Column(String(50), default="pending")

    student: Optional[User] = relationship("User", back_populates="assessments")
    lesson: Optional[Lesson] = relationship("Lesson", back_populates="assessments")
    attempts: "list[Attempt]" = relationship("Attempt", back_populates="assessment")

    __table_args__ = (
        Index("idx_assessment_student", "student_id"),
        Index("idx_assessment_subject", "subject_id"),
    )


class Attempt(Base):
    """Student attempt results on assessments."""

    __tablename__ = "attempts"

    id: int = Column(Integer, primary_key=True, index=True)
    assessment_id: int = Column(Integer, ForeignKey("assessments.id"))
    student_id: int = Column(Integer, ForeignKey("users.id"))
    score: float = Column(Float, default=0.0)
    max_score: float = Column(Float, default=100.0)
    time_taken_sec: int = Column(Integer, default=0)
    completed_at: datetime = Column(DateTime, default=datetime.utcnow)
    response_metadata: dict = Column(JSON, default={})

    assessment: Optional[Assessment] = relationship("Assessment", back_populates="attempts")
    student: Optional[User] = relationship("User", back_populates="attempts")

    __table_args__ = (
        Index("idx_attempt_student", "student_id"),
        Index("idx_attempt_assessment", "assessment_id"),
    )


class LearningState(Base):
    """Current learning state and mastery for each student-subject."""

    __tablename__ = "learning_states"

    id: int = Column(Integer, primary_key=True, index=True)
    student_id: int = Column(Integer, ForeignKey("users.id"))
    subject_id: int = Column(Integer, ForeignKey("subjects.id"))
    mastery_level: float = Column(Float, default=0.0)
    current_bloom_level: str = Column(String(50), default="understand")
    difficulty_offset: int = Column(Integer, default=0)
    total_attempts: int = Column(Integer, default=0)
    total_score: float = Column(Float, default=0.0)
    error_patterns: dict = Column(JSON, default={})
    last_updated: datetime = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    student: Optional[User] = relationship("User", back_populates="learning_states")
    subject: Optional[Subject] = relationship("Subject", back_populates="learning_states")

    __table_args__ = (
        Index("idx_learning_state_student", "student_id"),
        Index("idx_learning_state_subject", "subject_id"),
        Index("idx_learning_state_student_subject", "student_id", "subject_id"),
    )


class TeacherToolConfig(Base):
    """Teacher preferences and configurations."""

    __tablename__ = "teacher_tool_configs"

    id: int = Column(Integer, primary_key=True, index=True)
    teacher_id: int = Column(Integer, ForeignKey("users.id"))
    preferences: dict = Column(JSON, default={})
    default_grade_level: int = Column(Integer, default=9)
    bloom_distribution: dict = Column(JSON, default={})
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
    updated_at: datetime = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    teacher: Optional[User] = relationship("User", back_populates="teacher_tool_configs")

    __table_args__ = (Index("idx_teacher_config_teacher", "teacher_id"),)


class AnalyticsSnapshot(Base):
    """Weekly analytics snapshots for tracking progress."""

    __tablename__ = "analytics_snapshots"

    id: int = Column(Integer, primary_key=True, index=True)
    student_id: int = Column(Integer, ForeignKey("users.id"))
    week_start: datetime = Column(DateTime, nullable=False)
    metrics: dict = Column(JSON, default={})
    created_at: datetime = Column(DateTime, default=datetime.utcnow)

    student: Optional[User] = relationship("User", back_populates="analytics_snapshots")

    __table_args__ = (
        Index("idx_analytics_student", "student_id"),
        Index("idx_analytics_week", "week_start"),
    )


class TutorMessage(Base):
    """Conversation history with tutor."""

    __tablename__ = "tutor_messages"

    id: int = Column(Integer, primary_key=True, index=True)
    student_id: int = Column(Integer, ForeignKey("users.id"))
    subject_id: Optional[int] = Column(Integer, ForeignKey("subjects.id"))
    role: str = Column(String(20), default="user")
    content: str = Column(Text, nullable=False)
    language: str = Column(String(10), default="en")
    rag_context: str = Column(Text, default="")
    created_at: datetime = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        Index("idx_tutor_message_student", "student_id"),
        Index("idx_tutor_message_created", "created_at"),
    )

