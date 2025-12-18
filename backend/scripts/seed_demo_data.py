"""Seed script for comprehensive demo data."""
import asyncio
import sys
from datetime import datetime, timedelta
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy import select, delete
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
    ParentProfile,
    StudentProfile,
    Subject,
    TeacherProfile,
    User,
    TutorMessage,
)


async def seed_database():
    """Seed the database with comprehensive demo data."""
    print("🌱 Starting database seeding...")
    
    # Create engine
    db_url = settings.DATABASE_URL
    if db_url.startswith("postgresql://"):
        db_url = db_url.replace("postgresql://", "postgresql+asyncpg://", 1)
    
    engine = create_async_engine(db_url, echo=False)

    # Create session factory
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async with async_session() as session:
        print("🗑️  Clearing existing data...")
        
        # Clear existing data in correct order (respecting foreign keys)
        await session.execute(delete(TutorMessage))
        await session.execute(delete(Attempt))
        await session.execute(delete(LearningState))
        await session.execute(delete(Assessment))
        await session.execute(delete(Lesson))
        await session.execute(delete(ParentProfile))
        await session.execute(delete(TeacherProfile))
        await session.execute(delete(StudentProfile))
        await session.execute(delete(Subject))
        await session.execute(delete(User))
        await session.commit()
        print("✅ Existing data cleared")

        # ===== CREATE SUBJECTS =====
        print("\n📚 Creating subjects...")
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
            Subject(
                name="Bangla",
                name_bn="বাংলা",
                nctb_code="BAN-01",
                description="Bangla language and literature",
            ),
        ]
        session.add_all(subjects)
        await session.flush()
        print(f"✅ Created {len(subjects)} subjects")

        # ===== CREATE LESSONS =====
        print("\n📖 Creating lessons...")
        lessons = [
            # Mathematics lessons
            Lesson(
                subject_id=subjects[0].id,
                title="Basic Algebra",
                title_bn="বীজগণিত পরিচিতি",
                description="Introduction to variables, equations, and solving basic equations",
                content="Learn about variables (x, y), constants, and how to solve simple equations like 2x + 3 = 7",
                bloom_level="understand",
                difficulty=1,
                estimated_duration_min=30,
            ),
            Lesson(
                subject_id=subjects[0].id,
                title="Quadratic Equations",
                title_bn="দ্বিঘাত সমীকরণ",
                description="Solving quadratic equations using different methods",
                content="Master quadratic equations: ax² + bx + c = 0. Learn factoring, completing the square, and the quadratic formula.",
                bloom_level="apply",
                difficulty=4,
                estimated_duration_min=45,
            ),
            Lesson(
                subject_id=subjects[0].id,
                title="Pythagorean Theorem",
                title_bn="পিথাগোরাসের উপপাদ্য",
                description="Understanding and applying the Pythagorean theorem",
                content="a² + b² = c² - Learn how to find the hypotenuse of right triangles and solve real-world problems.",
                bloom_level="apply",
                difficulty=3,
                estimated_duration_min=35,
            ),
            # Science lessons
            Lesson(
                subject_id=subjects[1].id,
                title="Photosynthesis",
                title_bn="সালোকসংশ্লেষণ",
                description="Process of photosynthesis in plants",
                content="6CO₂ + 6H₂O + light → C₆H₁₂O₆ + 6O₂. Learn how plants convert light energy into chemical energy.",
                bloom_level="understand",
                difficulty=2,
                estimated_duration_min=35,
            ),
            Lesson(
                subject_id=subjects[1].id,
                title="Cell Division",
                title_bn="কোষ বিভাজন",
                description="Mitosis and Meiosis processes",
                content="Understand the two types of cell division: Mitosis (growth) and Meiosis (reproduction).",
                bloom_level="understand",
                difficulty=3,
                estimated_duration_min=40,
            ),
            Lesson(
                subject_id=subjects[1].id,
                title="Newton's Laws of Motion",
                title_bn="নিউটনের গতির সূত্র",
                description="Three fundamental laws of motion",
                content="1) Object at rest stays at rest 2) F=ma 3) Action-reaction pairs. Master classical mechanics.",
                bloom_level="analyze",
                difficulty=4,
                estimated_duration_min=50,
            ),
            # English lessons
            Lesson(
                subject_id=subjects[2].id,
                title="Parts of Speech",
                title_bn="পদের প্রকারভেদ",
                description="Nouns, verbs, adjectives, and more",
                content="Learn the 8 parts of speech: noun, pronoun, verb, adjective, adverb, preposition, conjunction, interjection.",
                bloom_level="remember",
                difficulty=1,
                estimated_duration_min=25,
            ),
            Lesson(
                subject_id=subjects[2].id,
                title="Literary Devices",
                title_bn="সাহিত্যিক কৌশল",
                description="Metaphor, simile, personification, and more",
                content="Master literary devices: metaphor, simile, alliteration, personification, hyperbole, irony.",
                bloom_level="analyze",
                difficulty=5,
                estimated_duration_min=40,
            ),
            # ICT lessons
            Lesson(
                subject_id=subjects[3].id,
                title="Programming Basics",
                title_bn="প্রোগ্রামিং মৌলিক",
                description="Introduction to programming concepts",
                content="Learn variables, data types, loops, conditionals, and functions. Start coding in Python!",
                bloom_level="understand",
                difficulty=2,
                estimated_duration_min=50,
            ),
            Lesson(
                subject_id=subjects[3].id,
                title="Web Development Fundamentals",
                title_bn="ওয়েব ডেভেলপমেন্ট মৌলিক",
                description="HTML, CSS, and JavaScript basics",
                content="Build your first website with HTML structure, CSS styling, and JavaScript interactivity.",
                bloom_level="apply",
                difficulty=3,
                estimated_duration_min=60,
            ),
            # Bangla lessons
            Lesson(
                subject_id=subjects[4].id,
                title="বাংলা ব্যাকরণ মৌলিক",
                title_bn="বাংলা ব্যাকরণ মৌলিক",
                description="Basic Bangla grammar",
                content="বর্ণ, শব্দ, বাক্য, পদ, কারক এবং বিভক্তি শিখুন।",
                bloom_level="understand",
                difficulty=2,
                estimated_duration_min=30,
            ),
        ]
        session.add_all(lessons)
        await session.flush()
        print(f"✅ Created {len(lessons)} lessons")

        # ===== CREATE TEACHERS =====
        print("\n👨‍🏫 Creating teachers...")
        teacher1 = User(
            name="মিসেস হাবিবা আক্তার",
            email="teacher1@learnos.ai",
            password_hash=hash_password("password123"),
            role="teacher",
            language_pref="bn",
        )
        teacher2 = User(
            name="Mr. Ahmed Rahman",
            email="teacher2@learnos.ai",
            password_hash=hash_password("password123"),
            role="teacher",
            language_pref="en",
        )
        session.add_all([teacher1, teacher2])
        await session.flush()

        # Create teacher profiles
        teacher_profile1 = TeacherProfile(
            user_id=teacher1.id,
            subjects="Mathematics,Science",
            school_name="Dhaka Model School",
        )
        teacher_profile2 = TeacherProfile(
            user_id=teacher2.id,
            subjects="English,ICT",
            school_name="Chittagong International School",
        )
        session.add_all([teacher_profile1, teacher_profile2])
        print(f"✅ Created 2 teachers")

        # ===== CREATE STUDENTS =====
        print("\n👨‍🎓 Creating students...")
        students_data = [
            {"name": "রাহিম হোসেন", "email": "student1@learnos.ai", "grade": 9, "target": "JSC", "lang": "bn"},
            {"name": "আয়েশা খান", "email": "student2@learnos.ai", "grade": 10, "target": "SSC", "lang": "bn"},
            {"name": "Karim Ahmed", "email": "student3@learnos.ai", "grade": 9, "target": "JSC", "lang": "en"},
            {"name": "Fatima Begum", "email": "student4@learnos.ai", "grade": 10, "target": "SSC", "lang": "both"},
            {"name": "সালিম আক্তার", "email": "student5@learnos.ai", "grade": 8, "target": "JSC", "lang": "bn"},
            {"name": "Nusrat Jahan", "email": "student6@learnos.ai", "grade": 9, "target": "SSC", "lang": "en"},
        ]

        students = []
        for student_data in students_data:
            user = User(
                name=student_data["name"],
                email=student_data["email"],
                password_hash=hash_password("password123"),
                role="student",
                language_pref=student_data["lang"],
            )
            session.add(user)
            await session.flush()

            profile = StudentProfile(
                user_id=user.id,
                grade_level=student_data["grade"],
                target_exam=student_data["target"],
                learning_speed="medium",
                preferred_language=student_data["lang"],
            )
            session.add(profile)
            students.append(user)
        
        print(f"✅ Created {len(students)} students")

        # ===== CREATE PARENTS =====
        print("\n👪 Creating parents...")
        parent1 = User(
            name="Mr. Hossain Rahman",
            email="parent1@learnos.ai",
            password_hash=hash_password("password123"),
            role="parent",
            language_pref="bn",
        )
        session.add(parent1)
        await session.flush()

        parent_profile1 = ParentProfile(
            user_id=parent1.id,
            children_ids=[students[0].id, students[1].id],  # Parent of first two students
        )
        session.add(parent_profile1)
        print(f"✅ Created 1 parent")

        await session.commit()

        # ===== CREATE LEARNING STATES =====
        print("\n📊 Creating learning states...")
        for student in students:
            for subject in subjects:
                # Vary mastery levels for realism
                base_mastery = 0.4 + (hash(f"{student.id}{subject.id}") % 40) / 100
                learning_state = LearningState(
                    student_id=student.id,
                    subject_id=subject.id,
                    mastery_level=min(0.95, base_mastery),
                    current_bloom_level="understand",
                    total_attempts=0,
                    total_score=0.0,
                    last_activity=datetime.utcnow() - timedelta(days=hash(student.id) % 7),
                )
                session.add(learning_state)
        print(f"✅ Created learning states for all student-subject pairs")

        # ===== CREATE ASSESSMENTS AND ATTEMPTS =====
        print("\n📝 Creating assessments and attempts...")
        base_date = datetime.utcnow() - timedelta(days=30)
        total_attempts = 0

        for student_idx, student in enumerate(students):
            # Each student attempts 3-5 lessons
            lesson_count = 3 + (student_idx % 3)
            
            for lesson_idx in range(min(lesson_count, len(lessons))):
                lesson = lessons[lesson_idx]
                
                assessment = Assessment(
                    student_id=student.id,
                    subject_id=lesson.subject_id,
                    lesson_id=lesson.id,
                    assessment_type="practice" if lesson_idx % 2 == 0 else "diagnostic",
                    questions_data=[
                        {"id": 1, "text": "Question 1", "type": "mcq"},
                        {"id": 2, "text": "Question 2", "type": "short_answer"},
                    ],
                )
                session.add(assessment)
                await session.flush()

                # Create 1-3 attempts per assessment (showing improvement)
                attempt_count = 1 + (hash(f"{student.id}{lesson.id}") % 3)
                for attempt_num in range(attempt_count):
                    # Scores improve with attempts
                    base_score = 50 + (attempt_num * 15)
                    variance = (hash(f"{student.id}{lesson.id}{attempt_num}") % 20)
                    score = min(100.0, float(base_score + variance))
                    
                    attempt = Attempt(
                        assessment_id=assessment.id,
                        student_id=student.id,
                        lesson_id=lesson.id,
                        score=score,
                        max_score=100.0,
                        bloom_level=lesson.bloom_level,
                        time_taken_sec=25 * 60 + (attempt_num * 5 * 60),
                        completed_at=base_date + timedelta(days=lesson_idx * 3 + attempt_num),
                        response_data={
                            "answers": [{"q": 1, "a": "Answer 1"}, {"q": 2, "a": "Answer 2"}],
                        },
                        response_metadata={
                            "mistakes": [f"mistake_{k}" for k in range(3 - attempt_num)],
                            "time_per_question": 180 - (attempt_num * 30),
                        },
                    )
                    session.add(attempt)
                    total_attempts += 1

                    # Update learning state
                    learning_state_result = await session.execute(
                        select(LearningState).where(
                            LearningState.student_id == student.id,
                            LearningState.subject_id == lesson.subject_id,
                        )
                    )
                    learning_state = learning_state_result.scalars().first()
                    
                    if learning_state:
                        learning_state.total_attempts += 1
                        learning_state.total_score += score
                        learning_state.mastery_level = min(
                            1.0, learning_state.total_score / (learning_state.total_attempts * 100)
                        )
                        learning_state.last_activity = attempt.completed_at
                        
                        # Advance Bloom level based on mastery
                        if learning_state.mastery_level > 0.8:
                            learning_state.current_bloom_level = "apply"
                        if learning_state.mastery_level > 0.9:
                            learning_state.current_bloom_level = "analyze"

        print(f"✅ Created {total_attempts} attempts across assessments")

        # ===== CREATE TUTOR MESSAGES =====
        print("\n💬 Creating tutor message history...")
        sample_conversations = [
            {
                "student": students[0],
                "messages": [
                    {"role": "user", "content": "কীভাবে দ্বিঘাত সমীকরণ সমাধান করবো?"},
                    {"role": "assistant", "content": "দ্বিঘাত সমীকরণ সমাধানের জন্য ax² + bx + c = 0 ফর্মুলা ব্যবহার করুন। সূত্র: x = [-b ± √(b² - 4ac)] / 2a", "rag_context": ["math_quadratic"]},
                    {"role": "user", "content": "একটি উদাহরণ দেখাতে পারবেন?"},
                    {"role": "assistant", "content": "অবশ্যই! ধরুন 2x² - 5x + 3 = 0\na=2, b=-5, c=3\nx = [5 ± √(25-24)] / 4 = [5 ± 1] / 4\nসুতরাং x = 1.5 অথবা x = 1", "rag_context": ["math_quadratic"]},
                ],
            },
            {
                "student": students[2],
                "messages": [
                    {"role": "user", "content": "What is photosynthesis?"},
                    {"role": "assistant", "content": "Photosynthesis is the process by which plants convert light energy into chemical energy. The equation is: 6CO₂ + 6H₂O + light → C₆H₁₂O₆ + 6O₂", "rag_context": ["science_photosynthesis"]},
                ],
            },
        ]

        for conv in sample_conversations:
            student = conv["student"]
            for msg in conv["messages"]:
                tutor_msg = TutorMessage(
                    student_id=student.id,
                    role=msg["role"],
                    content=msg["content"],
                    rag_context=msg.get("rag_context"),
                    created_at=datetime.utcnow() - timedelta(hours=hash(msg["content"]) % 48),
                )
                session.add(tutor_msg)
        
        print(f"✅ Created sample tutor conversations")

        await session.commit()

        # ===== SUMMARY =====
        print("\n" + "="*50)
        print("✅ DATABASE SEEDED SUCCESSFULLY!")
        print("="*50)
        print(f"\n📊 Summary:")
        print(f"  • {len(subjects)} subjects")
        print(f"  • {len(lessons)} lessons")
        print(f"  • {len(students)} students")
        print(f"  • 2 teachers")
        print(f"  • 1 parent")
        print(f"  • {total_attempts} assessment attempts")
        print(f"  • Sample tutor conversations")
        print(f"\n🔐 Demo Accounts:")
        print(f"  Student: student1@learnos.ai / password123")
        print(f"  Teacher: teacher1@learnos.ai / password123")
        print(f"  Parent:  parent1@learnos.ai / password123")
        print(f"\n🌐 All accounts use password: password123")
        print("="*50)

    await engine.dispose()


if __name__ == "__main__":
    try:
        asyncio.run(seed_database())
    except Exception as e:
        print(f"\n❌ Error seeding database: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
