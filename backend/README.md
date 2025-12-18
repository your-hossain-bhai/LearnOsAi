# LearnOS AI Backend

FastAPI-based backend for LearnOS AI - Bangladesh Edition. Provides authentication, adaptive learning, RAG-based tutoring, and analytics.

## Architecture

```
Backend Stack:
- FastAPI: Web framework
- PostgreSQL: Primary database
- Redis: Caching and Celery broker
- SQLAlchemy: ORM
- Qdrant: Vector database for RAG
- Celery: Background jobs
- OpenAI/Google Gemini: LLM providers
```

## Project Structure

```
app/
  ├── main.py              # FastAPI application
  ├── config.py            # Configuration management
  ├── database.py          # Database setup
  ├── deps.py              # Dependencies and auth
  ├── celery_app.py        # Celery configuration
  ├── models/              # SQLAlchemy models
  ├── schemas/             # Pydantic schemas
  ├── routers/             # API endpoints
  │   ├── auth.py
  │   ├── profiles.py
  │   ├── lessons.py
  │   ├── assessments.py
  │   ├── tutor.py
  │   ├── analytics.py
  │   ├── teacher.py
  │   └── offline_sync.py
  ├── services/            # Business logic
  │   ├── llm_client.py    # LLM abstraction
  │   ├── rag_engine.py    # RAG pipeline
  │   ├── adaptive_engine.py # Adaptive learning
  │   └── prediction_engine.py # ML predictions
  └── tasks/               # Celery tasks

alembic/                   # Database migrations
scripts/                   # Seed and utility scripts
```

## Setup

### 1. Environment Configuration

```bash
cp .env.example .env
# Edit .env with your API keys:
# - OPENAI_API_KEY
# - GOOGLE_API_KEY (optional)
# - DATABASE_URL
# - REDIS_URL
```

### 2. Install Dependencies

```bash
pip install -e .
```

### 3. Database Setup

Using Docker Compose (recommended):
```bash
docker-compose up -d postgres redis qdrant
```

Or manually:
```bash
# PostgreSQL
createdb learnos_ai

# Run Qdrant (Docker)
docker run -p 6333:6333 qdrant/qdrant:latest
```

### 4. Initialize Database

```bash
python scripts/seed_demo_data.py
python scripts/ingest_sample_nctb.py
```

### 5. Start Backend Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Or with Celery worker (for background tasks):
```bash
# Terminal 1: API Server
uvicorn app.main:app --reload

# Terminal 2: Celery Worker
celery -A app.celery_app worker --loglevel=info

# Terminal 3 (optional): Celery Beat (scheduled tasks)
celery -A app.celery_app beat --loglevel=info
```

## API Documentation

Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## Key Features

### Authentication
- JWT-based authentication
- Role-based access control (student, teacher, parent)
- Secure password hashing

### Adaptive Learning
- Bloom's taxonomy-based progression
- Performance-based level adjustment
- Personalized learning paths
- Error pattern tracking

### RAG-Based Tutor
- Qdrant vector database for content retrieval
- Multi-language support (English, Bangla)
- Context-aware responses
- Integration with LLM providers

### Analytics & Predictions
- Student performance tracking
- Mastery level calculation
- Dropout risk prediction
- Engagement scoring
- ML-based next score prediction

### Offline Support
- Batch sync for offline attempts
- Learning state caching
- Queued submissions

### Teacher Tools
- AI-powered lesson plan generation
- Quiz creation with Bloom levels
- Class analytics dashboard
- Student progress tracking

## Database Models

### User Management
- `User`: Core user with role and preferences
- `StudentProfile`: Student-specific settings
- `TeacherProfile`: Teacher information
- `ParentProfile`: Parent-child relationships

### Learning Content
- `Subject`: Academic subjects (Math, Science, etc.)
- `Lesson`: Learning modules with Bloom levels
- `Assessment`: Quizzes and assignments
- `Attempt`: Student attempt records

### Adaptive Learning
- `LearningState`: Student mastery per subject
- `TeacherToolConfig`: Teacher preferences

### Analytics
- `AnalyticsSnapshot`: Weekly performance snapshots
- `TutorMessage`: Conversation history

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT
- `GET /auth/me` - Get current user

### Profiles
- `GET /profiles/student` - Get student profile
- `PUT /profiles/student` - Update profile

### Learning
- `GET /lessons` - List lessons
- `GET /lessons/{id}` - Get lesson details
- `GET /lessons/next` - Get recommended lesson

### Assessments
- `POST /assessments` - Create assessment
- `POST /assessments/{id}/attempts` - Submit attempt
- `GET /assessments/{id}/attempts` - View attempts

### Tutor
- `POST /tutor/chat` - Send message to tutor
- `GET /tutor/chat-history` - Get chat history
- `POST /tutor/clear-history` - Clear history

### Analytics
- `GET /analytics/student/{id}` - Student analytics
- `GET /analytics/summary` - Quick summary
- `GET /analytics/class` - Class analytics

### Teacher Tools
- `POST /teacher/lesson-plan` - Generate lesson plan
- `POST /teacher/quiz` - Generate quiz
- `GET /teacher/class-analytics` - Class metrics

### Offline Sync
- `POST /offline-sync/batch` - Sync offline data
- `GET /offline-sync/status` - Sync status

## Demo Accounts

After seeding, use these test accounts:

```
Students:
  - rahim@student.ai / student123
  - ayesha@student.ai / student123
  - karim@student.ai / student123

Teachers:
  - teacher1@learnos.ai / teacher123
  - teacher2@learnos.ai / teacher123
```

## Configuration

Key environment variables:

```
# App
APP_NAME=LearnOS AI Backend
DEBUG=false

# Database
DATABASE_URL=postgresql://user:pass@localhost/learnos_ai

# Redis
REDIS_URL=redis://localhost:6379/0

# JWT
SECRET_KEY=your-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=30

# LLM
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
GOOGLE_API_KEY=...

# Qdrant
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=

# CORS
CORS_ORIGINS=["http://localhost:3000"]
```

## Testing

Run tests:
```bash
pytest
```

With coverage:
```bash
pytest --cov=app
```

## Deployment

### Using Docker Compose

```bash
docker-compose up --build
```

### Manual Deployment

1. Install system dependencies
2. Set environment variables
3. Install Python dependencies
4. Run database migrations
5. Start Uvicorn server

## Performance Considerations

- Database query optimization with indexes
- Redis caching for hot data (learning state)
- Async database operations
- Celery for background tasks
- RAG context caching

## Security

- All passwords are hashed with bcrypt
- JWT tokens with expiration
- Role-based access control
- CORS configuration
- Input validation with Pydantic
- SQL injection prevention (SQLAlchemy)

## Troubleshooting

### Database Connection Issues
```bash
# Check PostgreSQL
psql -U postgres -h localhost -d learnos_ai

# Check Redis
redis-cli ping
```

### Qdrant Issues
```bash
# Verify Qdrant is running
curl http://localhost:6333/health
```

### LLM API Issues
- Verify API keys in .env
- Check internet connectivity
- Confirm rate limits not exceeded

## Contributing

1. Create feature branch
2. Make changes with type hints
3. Run tests and linting
4. Submit pull request

## License

Part of LearnOS AI project
