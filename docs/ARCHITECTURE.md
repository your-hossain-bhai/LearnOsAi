# Architecture Overview

## System Design

```
┌─────────────────────────────────────────────────────────────────┐
│                      Frontend (Next.js)                         │
│              (Deployed on Browser/Mobile)                       │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTPS
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FastAPI Backend                              │
│                  (REST API Server)                              │
├─────────────────────────────────────────────────────────────────┤
│  • Authentication & Authorization                               │
│  • Student Profiles & Progress Tracking                         │
│  • Lesson Management                                            │
│  • Assessment & Attempt Handling                                │
│  • Analytics & Predictions                                      │
│  • Teacher Tools                                                │
│  • Offline Sync                                                 │
└────┬──────────────┬──────────────────┬──────────────┬───────────┘
     │              │                  │              │
     ▼              ▼                  ▼              ▼
┌──────────┐  ┌──────────┐  ┌──────────────┐  ┌──────────┐
│PostgreSQL│  │  Redis   │  │   Qdrant     │  │  Celery  │
│  (Primary│  │(Caching &│  │  (Vector DB) │  │(Async    │
│ Database)│  │ Broker)  │  │  for RAG)    │  │ Tasks)   │
└──────────┘  └──────────┘  └──────────────┘  └──────────┘
```

## Data Flow: AI Tutor

```
Student Input (Text)
    │
    ▼
┌──────────────────────┐
│ Parse & Validate     │
└──────────────────────┘
    │
    ▼
┌──────────────────────┐
│ Extract Embeddings   │  (LLM: text-embedding-3-large)
└──────────────────────┘
    │
    ▼
┌──────────────────────┐
│ Search Qdrant        │  (Retrieve relevant content)
│ (Vector DB)          │
└──────────────────────┘
    │
    ▼
┌──────────────────────┐
│ Build RAG Context    │  (Combine retrieved docs + history)
└──────────────────────┘
    │
    ▼
┌──────────────────────┐
│ Call LLM             │  (OpenAI GPT-4 or Google Gemini)
│ (with context)       │
└──────────────────────┘
    │
    ▼
┌──────────────────────┐
│ Generate Response    │  (Bangla/English)
└──────────────────────┘
    │
    ▼
┌──────────────────────┐
│ Store in DB          │  (TutorMessage)
│ & Cache              │
└──────────────────────┘
    │
    ▼
Return to Client
```

## Data Flow: Adaptive Learning

```
Student Submits Assessment
    │
    ▼
┌──────────────────────────┐
│ Process Attempt          │
│ (Score, Time, Response)  │
└──────────────────────────┘
    │
    ▼
┌──────────────────────────┐
│ Update Learning State    │
│ • Mastery Level          │
│ • Error Patterns         │
│ • Total Attempts         │
└──────────────────────────┘
    │
    ▼
┌──────────────────────────┐
│ Evaluate Progression     │
│ (Adaptive Engine)        │
├──────────────────────────┤
│ If score >= 80%:         │
│  → Progress to next      │
│    Bloom level           │
│                          │
│ If score < 50%:          │
│  → Regress to previous   │
│    Bloom level           │
└──────────────────────────┘
    │
    ▼
┌──────────────────────────┐
│ Cache Learning State     │
│ (Redis)                  │
└──────────────────────────┘
    │
    ▼
┌──────────────────────────┐
│ Schedule Analytics Task  │
│ (Celery)                 │
└──────────────────────────┘
    │
    ▼
Return Recommendation
```

## Bloom's Taxonomy Integration

```
Remember
    │
    ▼ (80% score)
Understand
    │
    ▼ (80% score)
Apply
    │
    ▼ (80% score)
Analyze
    │
    ▼ (80% score)
Evaluate
    │
    ▼ (80% score)
Create

Rules:
- Start at "Understand" for most topics
- Move up if 3 recent attempts avg >= 80%
- Move down if avg < 50%
- Each level has difficulty offset
```

## ML Pipeline

```
Historical Attempt Data
    │
    ▼
┌─────────────────────────┐
│ Feature Engineering     │
│ • Previous scores       │
│ • Time spent            │
│ • Attempt count         │
│ • Engagement metrics    │
└─────────────────────────┘
    │
    ▼
┌─────────────────────────┐
│ Train RandomForest      │
│ (SKLearn)               │
└─────────────────────────┘
    │
    ▼
Predictions:
├─ Next Score
├─ Dropout Risk
└─ Time to Mastery
```

## Database Schema

### User Management
```
User
├── id (PK)
├── name
├── email (unique)
├── password_hash
├── role (student|teacher|parent)
├── language_pref (en|bn)
├── created_at
└── Relationships
    ├── StudentProfile
    ├── TeacherProfile
    ├── Assessments
    ├── Attempts
    └── LearningStates
```

### Learning Content
```
Subject
├── id (PK)
├── name
├── name_bn
├── nctb_code
└── Lessons

Lesson
├── id (PK)
├── subject_id (FK)
├── title
├── bloom_level
├── difficulty
├── qdrant_doc_id
└── Assessments

Assessment
├── id (PK)
├── student_id (FK)
├── subject_id (FK)
├── lesson_id (FK)
└── Attempts

Attempt
├── id (PK)
├── assessment_id (FK)
├── student_id (FK)
├── score
├── time_taken_sec
└── response_metadata (JSON)
```

### Adaptive Learning
```
LearningState
├── id (PK)
├── student_id (FK)
├── subject_id (FK)
├── mastery_level (0-1)
├── current_bloom_level
├── difficulty_offset
├── error_patterns (JSON)
└── last_updated
```

## API Response Pattern

All endpoints return consistent format:

```json
{
  "data": {...},
  "meta": {
    "timestamp": "2025-01-15T10:30:00Z",
    "version": "0.1.0"
  }
}
```

Error responses:
```json
{
  "detail": "Error message",
  "status_code": 400,
  "error_code": "VALIDATION_ERROR"
}
```

## Authentication Flow

```
1. Register/Login
   └─> POST /auth/register or /auth/login
   └─> Returns JWT token

2. Make Requests
   └─> Include token in Authorization header
   └─> Header: "Authorization: Bearer {token}"

3. Token Validation
   └─> Extract token from request
   └─> Verify signature & expiration
   └─> Load user info from token

4. Access Control
   └─> Check user role
   └─> Verify permissions
   └─> Allow/deny request
```

## Caching Strategy

```
Redis Keys:
├── user:{user_id}:profile
├── user:{user_id}:learning_state:{subject_id}
├── assessment:{assessment_id}
├── lesson:{lesson_id}:content
└── analytics:{student_id}:week

TTL:
├── Profiles: 1 hour
├── Learning State: 15 minutes
├── Content: 24 hours
└── Analytics: 1 week
```

## Performance Optimization

1. **Database**
   - Indexes on frequently queried columns
   - Async database operations
   - Query optimization

2. **Caching**
   - Redis for hot data
   - Learning state caching
   - Content caching

3. **Background Jobs**
   - Celery for heavy computations
   - Async analytics updates
   - Scheduled reports

4. **RAG Pipeline**
   - Batch embedding generation
   - Vector DB query optimization
   - Context size limits

## Security Architecture

```
┌─────────────────────────────────────────┐
│         TLS/HTTPS Transport              │
└─────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────┐
│    Input Validation & Sanitization      │
│    (Pydantic Schemas)                   │
└─────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────┐
│    Authentication (JWT)                 │
├─────────────────────────────────────────┤
│    • Token in Authorization header      │
│    • Signature verification             │
│    • Expiration check                   │
└─────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────┐
│    Authorization (RBAC)                 │
├─────────────────────────────────────────┤
│    • Student can only see own data      │
│    • Teachers have class access         │
│    • Admins have full access            │
└─────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────┐
│    Password Hashing (bcrypt)            │
│    Database Encryption (optional)       │
└─────────────────────────────────────────┘
```

## Deployment Architecture

```
┌──────────────────────────────────────────┐
│         Docker Compose (Dev)             │
├──────────────────────────────────────────┤
│  • Frontend (Next.js)                    │
│  • Backend (FastAPI)                     │
│  • PostgreSQL                            │
│  • Redis                                 │
│  • Qdrant                                │
│  • Celery Worker                         │
└──────────────────────────────────────────┘

Production:
├─ Kubernetes cluster
├─ Managed PostgreSQL (Azure Database)
├─ Managed Redis (Azure Cache)
├─ Container Registry
└─ Load Balancer
```
