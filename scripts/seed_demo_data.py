"""Seed script for demo data."""
import asyncio
from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings
from app.database import Base
from app.deps import hash_password
from app.models import (
    Assessment,
    Attempt,
    LearningState,
    Lesson,
    StudentProfile,
    Subject,
    TeacherProfile,
    User,
)


async def seed_database():
    """Seed the database with demo data."""
    # Create engine
    engine = create_async_engine(
        settings.DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://"),
        echo=False,
    )

    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Create session factory
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async with async_session() as session:
        # Clear existing data
        for table in [
            User,
            StudentProfile,
            TeacherProfile,
            Subject,
            Lesson,
            Assessment,
            Attempt,
            LearningState,
        ]:
            stmt = select(table)
            result = await session.execute(stmt)
            for item in result.scalars().all():
                await session.delete(item)
        await session.commit()

        # Create subjects
        subjects = [
            Subject(
                name="Mathematics",
                name_bn="গণিত",
                nctb_code="MATH-01",
                description="Core mathematics including algebra, geometry, and calculus",
            ),
            Subject(
                name="Science",
                name_bn="বিজ্ঞান",
                nctb_code="SCI-01",
                description="Biology, Chemistry, and Physics",
            ),
            Subject(
                name="English",
                name_bn="ইংরেজি",
                nctb_code="ENG-01",
                description="English language and literature",
            ),
            Subject(
                name="ICT",
                name_bn="তথ্যপ্রযুক্তি",
                nctb_code="ICT-01",
                description="Information and Communication Technology",
            ),
        ]
        session.add_all(subjects)
        await session.flush()

        # Create lessons
        lessons = [
            Lesson(
                subject_id=subjects[0].id,
                title="Basic Algebra",
                title_bn="বীজগণিত পরিচিতি",
                description="Introduction to variables, equations, and solving basic equations",
                bloom_level="understand",
                difficulty=1,
                estimated_duration_min=30,
            ),
            Lesson(
                subject_id=subjects[0].id,
                title="Quadratic Equations",
                title_bn="দ্বিঘাত সমীকরণ",
                description="Solving quadratic equations using different methods",
                bloom_level="apply",
                difficulty=4,
                estimated_duration_min=45,
            ),
            Lesson(
                subject_id=subjects[1].id,
                title="Photosynthesis",
                title_bn="সালোকসংশ্লেষণ",
                description="Process of photosynthesis in plants",
                bloom_level="understand",
                difficulty=2,
                estimated_duration_min=35,
            ),
            Lesson(
                subject_id=subjects[2].id,
                title="Shakespeare's Works",
                title_bn="শেক্সপিয়ারের নাটক",
                description="Overview of major works and themes",
                bloom_level="analyze",
                difficulty=5,
                estimated_duration_min=40,
            ),
            Lesson(
                subject_id=subjects[3].id,
                title="Programming Basics",
                title_bn="প্রোগ্রামিং মৌলিক",
                description="Introduction to programming concepts",
                bloom_level="understand",
                difficulty=2,
                estimated_duration_min=50,
            ),
        ]
        session.add_all(lessons)
        await session.flush()

        # Create teachers
        teacher1 = User(
            name="মিসেস হাবিবা আক্তার",
            email="teacher1@learnos.ai",
            password_hash=hash_password("teacher123"),
            role="teacher",
            language_pref="bn",
        )
        teacher2 = User(
            name="Mr. Ahmed Khan",
            email="teacher2@learnos.ai",
            password_hash=hash_password("teacher123"),
            role="teacher",
            language_pref="en",
        )
        session.add_all([teacher1, teacher2])
        await session.flush()

        # Create teacher profiles
        teacher_profile1 = TeacherProfile(user_id=teacher1.id, subjects="Math,Science", school_name="Dhaka School")
        teacher_profile2 = TeacherProfile(user_id=teacher2.id, subjects="English,ICT", school_name="Dhaka School")
        session.add_all([teacher_profile1, teacher_profile2])

        # Create students with diverse names
        students_data = [
            {"name": "রাহিম হোসেন", "email": "rahim@student.ai", "grade": 9, "target": "JSC"},
            {"name": "আয়েশা খান", "email": "ayesha@student.ai", "grade": 10, "target": "SSC"},
            {"name": "Karim Ahmed", "email": "karim@student.ai", "grade": 9, "target": "JSC"},
            {"name": "Fatima Begum", "email": "fatima@student.ai", "grade": 10, "target": "SSC"},
            {"name": "সালিম আক্তার", "email": "salim@student.ai", "grade": 8, "target": "JSC"},
        ]

        students = []
        for student_data in students_data:
            user = User(
                name=student_data["name"],
                email=student_data["email"],
                password_hash=hash_password("student123"),
                role="student",
                language_pref="bn" if student_data["name"][0] < "Z" else "en",
            )
            session.add(user)
            await session.flush()

            profile = StudentProfile(
                user_id=user.id,
                grade_level=student_data["grade"],
                target_exam=student_data["target"],
                learning_speed="medium",
            )
            session.add(profile)
            students.append(user)

        await session.commit()

        # Create assessments and attempts with varied performance
        base_date = datetime.utcnow() - timedelta(days=30)

        for student in students:
            for subject in subjects:
                # Create learning state
                learning_state = LearningState(
                    student_id=student.id,
                    subject_id=subject.id,
                    mastery_level=0.6,
                    current_bloom_level="understand",
                    total_attempts=0,
                )
                session.add(learning_state)

            # Create assessments with attempts
            for i, lesson in enumerate(lessons):
                assessment = Assessment(
                    student_id=student.id,
                    subject_id=lesson.subject_id,
                    lesson_id=lesson.id,
                    assessment_type="practice" if i % 2 == 0 else "diagnostic",
                )
                session.add(assessment)
                await session.flush()

                # Create multiple attempts for this assessment
                for j in range(1, 4):
                    score = 60 + (j * 10) + (hash(student.id + lesson.id) % 20)
                    attempt = Attempt(
                        assessment_id=assessment.id,
                        student_id=student.id,
                        score=min(100.0, float(score)),
                        max_score=100.0,
                        time_taken_sec=30 * 60 + (j * 5 * 60),
                        completed_at=base_date + timedelta(days=i * 7 + j),
                        response_metadata={
                            "mistakes": [f"mistake_{k}" for k in range(j)],
                            "time_per_question": 180,
                        },
                    )
                    session.add(attempt)

                    # Update learning state
                    learning_state = (
                        (await session.execute(
                            select(LearningState).where(
                                LearningState.student_id == student.id
                                and LearningState.subject_id == lesson.subject_id
                            )
                        ))
                        .scalars()
                        .first()
                    )
                    if learning_state:
                        learning_state.total_attempts += 1
                        learning_state.total_score += float(score)
                        learning_state.mastery_level = min(
                            1.0, learning_state.total_score / (learning_state.total_attempts * 100)
                        )

        await session.commit()

        print("✅ Database seeded successfully!")
        print(f"  - {len(subjects)} subjects created")
        print(f"  - {len(lessons)} lessons created")
        print(f"  - {len(students)} students created")
        print(f"  - Demo accounts ready to use")

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(seed_database())
