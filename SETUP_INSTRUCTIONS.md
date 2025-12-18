# LearnOS AI - Setup & Database Seeding Instructions

## Prerequisites

You need to have either:
1. **Docker Desktop** installed (Recommended)
2. **PostgreSQL**, **Redis**, and **Qdrant** installed locally

## Option 1: Docker Setup (Recommended - One Command)

### Install Docker Desktop
Download and install from: https://www.docker.com/products/docker-desktop

### Start Everything with One Command

```bash
cd d:\learnos-ai
docker-compose up -d
```

This will:
- Start PostgreSQL (port 5432)
- Start Redis (port 6379)  
- Start Qdrant (port 6333)
- Run Alembic migrations
- **Automatically seed the database with demo data**
- **Automatically ingest NCTB content into Qdrant**
- Start the backend API (port 8000)
- Start the frontend (port 3000)

### Access the Application

After 2-3 minutes for initialization:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Qdrant Dashboard: http://localhost:6333/dashboard

### Demo Login Credentials

```
Student:  rahim@student.ai / student123
Teacher:  teacher1@learnos.ai / teacher123
Parent:   parent1@learnos.ai / parent123
```

---

## Option 2: Manual Local Setup

### 1. Install PostgreSQL

Download and install from: https://www.postgresql.org/download/

During installation:
- Default username: `postgres`
- Password: Remember this (default in examples: `postgres`)
- Port: 5432

### 2. Install Redis

Download and install from: https://redis.io/download/

Default port: 6379

### 3. Install Qdrant

```bash
# Download Qdrant standalone binary or Docker (if Docker is available)
# Or use: docker run -p 6333:6333 qdrant/qdrant
```

### 4. Create Database

```bash
# Connect to PostgreSQL
psql -U postgres

# In psql shell:
CREATE DATABASE learnos_ai;
\q
```

### 5. Setup Backend Environment

```bash
cd d:\learnos-ai\backend

# Create .env file (copy from .env.example and update if needed)
copy .env.example .env

# Edit .env and ensure:
# DATABASE_URL=postgresql://postgres:postgres@localhost:5432/learnos_ai
# REDIS_URL=redis://localhost:6379/0
```

### 6. Install Python Dependencies

```bash
# Use Python 3.14+ (what's installed on your system)
C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe -m pip install -e .
```

### 7. Run Migrations

```bash
cd d:\learnos-ai\backend
C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe -m alembic upgrade head
```

### 8. Seed the Database

```bash
C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe -m scripts.seed_demo_data
```

**Expected output:**
```
🌱 Starting database seeding...
🗑️  Clearing existing data...
✅ Seeding complete!

Summary:
- Subjects: 4
- Lessons: 15
- Students: 10
- Teachers: 2
- Parents: 3
- Assessment Attempts: 150+
- Learning States: 40
```

### 9. Ingest NCTB Content

```bash
C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe -m scripts.ingest_sample_nctb
```

**Expected output:**
```
🚀 Ingesting NCTB educational content into Qdrant...
✅ Successfully ingested 20+ educational documents
```

### 10. Start the Backend

```bash
C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 11. Start the Frontend (in another terminal)

```bash
cd d:\learnos-ai\frontend
npm run dev
```

---

## Database Seeding Details

### What Gets Seeded

**Subjects (4):**
- Mathematics (গণিত)
- Science (বিজ্ঞান)
- English (ইংরেজি)
- ICT (তথ্যপ্রযুক্তি)

**Lessons (15):**
- Varied Bloom levels (remember → create)
- Difficulty levels (1-8)
- Bilingual content (English & Bangla)

**Users (15 total):**
- 10 Students (diverse Bangla/English names)
- 2 Teachers (different specialties)
- 3 Parents (with child relationships)

**Assessment Data:**
- 150+ historical attempts per student
- 30-day data with realistic score progression (60-100)
- Time tracking and performance metrics
- Learning states with mastery levels (0.4-0.9)

**NCTB Content (20+ documents):**
- 6 Mathematics topics
- 5 Science topics
- 5 English topics
- 4 ICT topics
- All bilingual (Bangla + English)
- Stored in Qdrant for RAG retrieval

### Demo Accounts

| Type | Email | Password | Details |
|------|-------|----------|---------|
| Student | rahim@student.ai | student123 | Grade 9, JSC target |
| Student | ayesha@student.ai | student123 | Grade 10, SSC target |
| Student | (8 more...) | student123 | Various grades |
| Teacher | teacher1@learnos.ai | teacher123 | Math/Science specialist |
| Teacher | teacher2@learnos.ai | teacher123 | English/ICT specialist |
| Parent | parent1@learnos.ai | parent123 | Parent of rahim |
| Parent | parent2@learnos.ai | parent123 | Parent of ayesha |
| Parent | parent3@learnos.ai | parent123 | Parent of karim |

---

## Verification

### Check Database Seeding

```bash
# Connect to PostgreSQL
psql -U postgres -d learnos_ai -c "SELECT COUNT(*) FROM users;"
# Should show: 15 (10 students + 2 teachers + 3 parents)

psql -U postgres -d learnos_ai -c "SELECT COUNT(*) FROM lessons;"
# Should show: 15

psql -U postgres -d learnos_ai -c "SELECT COUNT(*) FROM attempts;"
# Should show: 150+
```

### Check Qdrant Content

Visit: http://localhost:6333/dashboard

Should see:
- Collection: `nctb_content`
- 20+ documents with metadata

### Test API

```bash
curl http://localhost:8000/api/health
# Should return: {"status": "healthy"}
```

### Test Frontend

Visit: http://localhost:3000
Login with: rahim@student.ai / student123

Should see:
- Student dashboard with mastery charts
- Lessons by subject
- Assessment history

---

## Troubleshooting

### Database Connection Error

**Error:** `ConnectionRefusedError: [WinError 1225]`

**Solution:**
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Verify port 5432 is not blocked

### Module Not Found Errors

**Error:** `ModuleNotFoundError: No module named 'sqlalchemy'`

**Solution:**
```bash
cd d:\learnos-ai\backend
C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe -m pip install -e .
```

### Docker Not Found

**Error:** `docker: The term 'docker' is not recognized`

**Solution:**
- Install Docker Desktop: https://www.docker.com/products/docker-desktop
- Or follow "Option 2: Manual Local Setup" above

### Import Errors in Models

**Solution:**
Models have been patched with `__allow_unmapped__ = True` for SQLAlchemy 2.0 compatibility. This is already done in your codebase.

---

## Next Steps

After successful seeding:

1. **Explore Demo Data**
   - Login as student to view lessons and assessments
   - Login as teacher to view student analytics
   - Login as parent to monitor child progress

2. **Test RAG/AI Tutor**
   - Navigate to Tutor page
   - Ask questions about subjects
   - Verify NCTB content is retrieved

3. **Review Endpoints**
   - Visit http://localhost:8000/docs
   - Try various API endpoints
   - Check response formats

4. **Customize Data**
   - Modify seed scripts in `backend/scripts/`
   - Add more students, lessons, or assessments
   - Update NCTB content as needed

---

## Script Files

All seeding logic is in:
- **Database seeding**: `backend/scripts/seed_demo_data.py`
- **NCTB ingestion**: `backend/scripts/ingest_sample_nctb.py`
- **Bash/Windows init**: `backend/scripts/init_db.sh` or `init_db.bat`

These scripts are automatically run in Docker during container startup.

