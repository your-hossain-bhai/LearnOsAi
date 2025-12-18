# Database Scripts

Scripts for initializing and populating the LearnOS AI database.

## 📁 Files

### `seed_demo_data.py`
Seeds the database with comprehensive demo data including:
- **Subjects**: Mathematics, Science, English, ICT, Bangla
- **Lessons**: 11 lessons across all subjects with Bangla + English content
- **Users**:
  - 6 Students (diverse names, grades 8-10)
  - 2 Teachers
  - 1 Parent (linked to first 2 students)
- **Learning States**: For all student-subject pairs
- **Assessments & Attempts**: Realistic attempt history with improving scores
- **Tutor Messages**: Sample conversation history

**Demo Accounts Created:**
```
Student: student1@learnos.ai / password123
Teacher: teacher1@learnos.ai / password123
Parent:  parent1@learnos.ai / password123
```

### `ingest_sample_nctb.py`
Ingests NCTB-aligned educational content into Qdrant vector database for RAG:
- **Mathematics**: Algebra, Quadratic Equations, Pythagorean Theorem
- **Science**: Photosynthesis, Cell Division, Newton's Laws
- **English**: Parts of Speech, Literary Devices
- **ICT**: Python Programming, Web Development
- **Bangla**: Grammar Basics

All content is bilingual (Bangla + English) and aligned with Bangladesh NCTB curriculum.

### `init_db.sh` / `init_db.bat`
Convenience scripts that run both seeding and ingestion in sequence.

---

## 🚀 Usage

### From Docker Container (Automatic)

When using Docker Compose, these scripts run **automatically** on container startup:

```bash
docker-compose up -d
# Migrations → Seeding → NCTB Ingestion → API starts
```

The backend container command handles this sequence.

### Manual Execution

#### Inside Docker Container

```bash
# Enter container
docker-compose exec backend bash

# Run migrations
alembic upgrade head

# Seed demo data
python scripts/seed_demo_data.py

# Ingest NCTB content
python scripts/ingest_sample_nctb.py
```

#### Local Development

```bash
cd backend

# Make sure you have dependencies installed
pip install -e .

# Set environment variables
export DATABASE_URL="postgresql://postgres:postgres@localhost:5432/learnos_ai"
export QDRANT_URL="http://localhost:6333"

# Run migrations
alembic upgrade head

# Seed demo data
python scripts/seed_demo_data.py

# Ingest NCTB content  
python scripts/ingest_sample_nctb.py
```

---

## 📊 What Gets Created

### Database Tables Populated

| Table | Count | Description |
|-------|-------|-------------|
| **users** | 9 | 6 students + 2 teachers + 1 parent |
| **student_profiles** | 6 | Student-specific settings |
| **teacher_profiles** | 2 | Teacher information |
| **parent_profiles** | 1 | Parent with 2 children |
| **subjects** | 5 | Math, Science, English, ICT, Bangla |
| **lessons** | 11 | Across all subjects |
| **learning_states** | 30 | 6 students × 5 subjects |
| **assessments** | ~18 | Multiple per student |
| **attempts** | ~50+ | 1-3 attempts per assessment |
| **tutor_messages** | ~10 | Sample conversations |

### Qdrant Collections Populated

| Collection | Documents | Description |
|------------|-----------|-------------|
| **nctb_content** | 11 | Educational content for RAG |

---

## 🔄 Re-seeding

To clear and re-seed the database:

### Using Docker

```bash
# Stop containers
docker-compose down

# Remove volumes (deletes all data)
docker-compose down -v

# Start fresh (auto-seeds on startup)
docker-compose up -d
```

### Manual Re-seed

```bash
# Option 1: Drop and recreate database
docker-compose exec postgres psql -U postgres -c "DROP DATABASE learnos_ai;"
docker-compose exec postgres psql -U postgres -c "CREATE DATABASE learnos_ai;"

# Option 2: Run seeding script again (it clears data first)
docker-compose exec backend python scripts/seed_demo_data.py
```

---

## 🧪 Testing

Verify seeding worked:

```bash
# Check user count
docker-compose exec postgres psql -U postgres -d learnos_ai -c "SELECT COUNT(*) FROM users;"

# List all subjects
docker-compose exec postgres psql -U postgres -d learnos_ai -c "SELECT name, name_bn FROM subjects;"

# Check Qdrant collections
curl http://localhost:6333/collections/nctb_content
```

---

## 🐛 Troubleshooting

### "Database connection failed"
```bash
# Check if PostgreSQL is running
docker-compose ps postgres

# Check connection string
echo $DATABASE_URL
```

### "Qdrant connection failed"
```bash
# Check if Qdrant is running
docker-compose ps qdrant

# Test Qdrant health
curl http://localhost:6333/health
```

### "Seeding script hangs"
```bash
# Check backend logs
docker-compose logs -f backend

# Database might not be ready - wait longer or check health:
docker-compose ps
```

### "NCTB ingestion fails"
This is non-fatal - the RAG engine requires Qdrant. If Qdrant isn't running:
```bash
# Start Qdrant first
docker-compose up -d qdrant

# Then run ingestion
docker-compose exec backend python scripts/ingest_sample_nctb.py
```

---

## 📝 Customization

### Adding More Demo Users

Edit `seed_demo_data.py`:

```python
students_data = [
    # Add your custom students
    {"name": "Your Name", "email": "your@email.com", "grade": 10, "target": "SSC", "lang": "en"},
]
```

### Adding More NCTB Content

Edit `ingest_sample_nctb.py`:

```python
documents = [
    {
        "id": "your_custom_id",
        "title": "Your Topic Title",
        "content": """
        Your educational content here...
        """,
        "metadata": {
            "subject": "Mathematics",
            "grade": "9-10",
            "topic": "Your Topic",
            "difficulty": "medium",
        },
    },
]
```

---

## 🎓 Demo Account Usage

After seeding, you can login with:

### Students (6 accounts)
- `student1@learnos.ai` - রাহিম হোসেন (Grade 9, Bangla)
- `student2@learnos.ai` - আয়েশা খান (Grade 10, Bangla)
- `student3@learnos.ai` - Karim Ahmed (Grade 9, English)
- `student4@learnos.ai` - Fatima Begum (Grade 10, Both)
- `student5@learnos.ai` - সালিম আক্তার (Grade 8, Bangla)
- `student6@learnos.ai` - Nusrat Jahan (Grade 9, English)

**Password for all:** `password123`

### Teachers (2 accounts)
- `teacher1@learnos.ai` - মিসেস হাবিবা আক্তার (Math, Science)
- `teacher2@learnos.ai` - Mr. Ahmed Rahman (English, ICT)

**Password:** `password123`

### Parents (1 account)
- `parent1@learnos.ai` - Mr. Hossain Rahman (Parent of student1 & student2)

**Password:** `password123`

---

## 📚 Data Characteristics

### Realistic Features

- **Varying Performance**: Students have different mastery levels (40%-95%)
- **Improvement Over Time**: Attempts show score improvement
- **Language Diversity**: Mix of Bangla, English, and bilingual users
- **Grade Levels**: Students in grades 8-10 (JSC/SSC)
- **Recent Activity**: Timestamps within last 30 days
- **Conversation History**: Sample tutor chat exchanges
- **Parent-Child Links**: Parent profile connected to students

### Bloom's Taxonomy Levels

Lessons span all 6 cognitive levels:
- Remember (basic recall)
- Understand (comprehension)
- Apply (use knowledge)
- Analyze (examine relationships)
- Evaluate (make judgments)
- Create (produce new work)

---

## ✅ Success Indicators

After running scripts, you should see:

```
✅ Database seeded successfully!
  • 5 subjects
  • 11 lessons
  • 6 students
  • 2 teachers
  • 1 parent
  • 50+ assessment attempts
  • Sample tutor conversations

📚 NCTB CONTENT INGESTION COMPLETE!
  • Successfully ingested: 11 documents
  • Content Coverage: Math, Science, English, ICT, Bangla
  • Languages: Bangla + English
  • Grades: 7-10
```

---

## 🔗 Related Documentation

- [Backend README](../README.md) - Backend setup and development
- [API Reference](../../docs/API_REFERENCE.md) - API endpoints
- [Database Schema](../alembic/versions/001_initial_schema.py) - Table definitions
- [RAG Pipeline](../../docs/RAG_PIPELINE.md) - Vector database details

---

**Last Updated**: December 2024  
**Maintainer**: LearnOS AI Team
