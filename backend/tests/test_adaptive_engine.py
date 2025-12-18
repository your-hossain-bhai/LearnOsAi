"""Tests for adaptive learning engine."""
import pytest
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.models import User, StudentProfile, Subject, LearningState, Assessment, Attempt
from app.services.adaptive_engine import AdaptiveEngine
from app.deps import hash_password


@pytest.fixture
async def test_db():
    """Create test database."""
    engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    
    async with async_session() as session:
        yield session
    
    await engine.dispose()


@pytest.mark.asyncio
async def test_initialize_learning_state(test_db):
    """Test learning state initialization."""
    # Create test user
    user = User(
        name="Test Student",
        email="test@example.com",
        password_hash=hash_password("password"),
        role="student",
    )
    test_db.add(user)
    await test_db.flush()
    
    # Create subject
    subject = Subject(name="Math", nctb_code="MATH-01")
    test_db.add(subject)
    await test_db.flush()
    
    # Initialize learning state
    state = await AdaptiveEngine.initialize_student_learning_state(
        test_db, user.id, subject.id
    )
    
    assert state.student_id == user.id
    assert state.subject_id == subject.id
    assert state.mastery_level == 0.0
    assert state.current_bloom_level == "understand"


@pytest.mark.asyncio
async def test_bloom_level_progression(test_db):
    """Test Bloom level progression on high scores."""
    # Setup
    user = User(
        name="Test Student",
        email="test@example.com",
        password_hash=hash_password("password"),
        role="student",
    )
    test_db.add(user)
    await test_db.flush()
    
    subject = Subject(name="Math", nctb_code="MATH-01")
    test_db.add(subject)
    await test_db.flush()
    
    # Initialize state
    state = await AdaptiveEngine.initialize_student_learning_state(
        test_db, user.id, subject.id
    )
    
    # Simulate good performance
    for i in range(3):
        await AdaptiveEngine.update_from_attempt(
            test_db, user.id, subject.id, 85.0, 60, {}
        )
    
    # Check progression
    updated_state = await test_db.get(LearningState, state.id)
    assert updated_state.mastery_level > 0.8
