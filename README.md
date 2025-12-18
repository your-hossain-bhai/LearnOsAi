# LearnOS AI - Bangladesh Edition

An AI-powered adaptive learning platform combining cutting-edge machine learning with Bangladesh's NCTB curriculum.

**"An AI Learning Companion that learns how you learn."**

---

## 🚀 **Quick Start**

**Windows:**
```cmd
start.bat
```

**Linux/Mac:**
```bash
./start.sh
```

**Or manually:**
```bash
docker-compose up -d
```

Then open http://localhost:3000 and login with `student1@learnos.ai` / `password123`

**📖 See [DOCKER_RUN.md](DOCKER_RUN.md) for complete instructions | [QUICK_START.md](QUICK_START.md) for commands**

---

## How to run (developer workflow)

### Local (Windows)
- Install Node.js 20 LTS (recommended) and npm.
- Backend:
	```cmd
	cd backend
	C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000
	```
- Frontend (safe to delete `node_modules` and `.next` before reinstall):
	```cmd
	cd frontend
	npm install
	npm run dev
	```
- Open http://localhost:3000 (frontend) and http://localhost:8000/docs (backend).

Notes for Windows:
- Dev script uses file polling to avoid watcher issues.
- If things look stale, remove `.next` and restart `npm run dev`.

### Docker (frontend + backend + data services)
```bash
cd infra
docker-compose up --build
```
Services:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- Postgres: localhost:5432
- Redis: localhost:6379
- Qdrant: http://localhost:6333

## 🎯 Key Features

### 🤖 Adaptive AI Learning
- **Bloom's Taxonomy**: Progress through 6 cognitive levels from remember → understand → apply → analyze → evaluate → create
- **Personalized Paths**: Content difficulty adapts based on performance
- **Error Pattern Analysis**: Identifies and addresses common mistakes
- **Performance Prediction**: ML-based next score and dropout risk prediction

### 🎓 AI Tutor (RAG-Powered)
- **Context-Aware Responses**: Uses vector database (Qdrant) for relevant content retrieval
- **Multi-Language**: Seamless Bangla ↔ English support
- **Interactive Chat**: Real-time tutoring with conversation history
- **Curriculum-Aligned**: Trained on NCTB (Bangladesh National Curriculum)

### 👨‍🏫 Teacher Co-Pilot
- **AI Lesson Planning**: Generate comprehensive lesson plans with activities, homework, resources
- **Quiz Generation**: Automatically create MCQs/short answer questions aligned with Bloom levels
- **Class Analytics**: Visualize student mastery distribution, weak areas, dropout risk
- **Student Tracking**: Monitor individual progress and engagement

### 📱 Offline-First Architecture
- **IndexedDB Caching**: Work offline with cached lessons and chat history
- **Batch Sync**: Sync attempts and progress when back online
- **Low-Bandwidth**: Optimized for Bangladesh's connectivity challenges

### 📊 Analytics & Insights
- **Student Dashboard**: Visualize mastery by subject, weekly improvement, engagement
- **Predictive Alerts**: Early dropout risk detection with intervention recommendations
- **Engagement Scoring**: Encourage consistent learning with streak tracking
- **Progress Charts**: Visual representation of learning trajectory

## 🏗️ Tech Stack

### Frontend
- **Next.js 13.5 (App Router)** with TypeScript
- **TypeScript** with strict typing
- **Tailwind CSS** + ShadCN UI
- **Framer Motion** for animations
- **Recharts** for analytics visualization

### Backend
- **FastAPI** with async support
- **PostgreSQL** for data persistence
- **Redis** for caching + Celery broker
- **SQLAlchemy** ORM with Alembic migrations
- **Qdrant** vector database for RAG

### AI/ML
- **OpenAI GPT-4** or Google Gemini for tutor
- **Text Embedding 3 Large** for semantic search
- **Scikit-Learn + XGBoost** for predictions
- **Celery** for async tasks

## 📁 Project Structure

```
learnos-ai/
├── frontend/                 # Next.js app
│   ├── app/                 # App Router
│   ├── components/          # Reusable components
│   ├── lib/                 # Utilities & API client
│   └── public/              # Static assets
├── backend/                 # FastAPI
│   ├── app/
│   │   ├── main.py          # FastAPI app
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── routers/         # API endpoints
│   │   └── services/        # Business logic
│   ├── alembic/             # DB migrations
│   ├── tests/               # Unit tests
│   └── pyproject.toml       # Dependencies
├── infra/
│   └── docker-compose.yml   # Local development
├── scripts/
│   ├── seed_demo_data.py    # Initialize demo data
│   └── ingest_sample_nctb.py # Load NCTB content
├── docs/
│   ├── ARCHITECTURE.md      # System design
│   ├── API_REFERENCE.md     # API documentation
│   ├── RAG_PIPELINE.md      # RAG implementation
│   └── ADAPTIVE_ENGINE.md   # Adaptive learning
└── README.md
```

## 🚀 Quick Start

### 🐳 **One-Command Start (Docker - RECOMMENDED)**

```bash
# 1. Copy environment file
cp .env.example .env

# 2. Add your API keys to .env (optional for testing)
# Edit .env and add OPENAI_API_KEY and/or GOOGLE_API_KEY

# 3. Start everything with one command
docker-compose up -d

# 4. Open your browser
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000/docs
```

**That's it! The platform is ready in 2-3 minutes.** 🎉

The database is automatically migrated and seeded with demo data on first run.

**📖 For detailed Docker instructions, see [DOCKER_RUN.md](DOCKER_RUN.md)**

---

### 🛠️ **Manual Setup (Without Docker)**

#### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 16+
- Redis 7+
- Qdrant (Docker recommended)

#### 1. Clone Repository
```bash
cd d:\learnos-ai
```

#### 2. Start Infrastructure Services
```bash
# PostgreSQL (install or use Docker)
docker run -d -p 5432:5432 -e POSTGRES_PASSWORD=postgres postgres:16-alpine

# Redis
docker run -d -p 6379:6379 redis:7-alpine

# Qdrant
docker run -d -p 6333:6333 qdrant/qdrant:latest
```

#### 3. Setup Backend
```bash
cd backend
cp .env.example .env
# Edit .env: Add OPENAI_API_KEY, DATABASE_URL, etc.

pip install -e .
alembic upgrade head
python scripts/seed_demo_data.py
uvicorn app.main:app --reload
```

**Backend URL**: http://localhost:8000

#### 4. Setup Frontend
```bash
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local: Set NEXT_PUBLIC_API_URL=http://localhost:8000

npm run dev
```

**Frontend URL**: http://localhost:3000

---

### 👤 Demo Accounts

After starting (Docker auto-seeds these accounts):

```
Student:  student1@learnos.ai / password123
Teacher:  teacher1@learnos.ai / password123
Parent:   parent1@learnos.ai / password123
```

---

### 🌐 Access URLs

| Service | URL | Description |
|---------|-----|-------------|
| **Frontend** | http://localhost:3000 | Main application |
| **Backend API** | http://localhost:8000 | REST API |
| **API Docs** | http://localhost:8000/docs | Swagger UI |
| **Qdrant** | http://localhost:6333/dashboard | Vector DB |

## 📚 Documentation

- **[Architecture](docs/ARCHITECTURE.md)** - System design, data flow, deployment
- **[API Reference](docs/API_REFERENCE.md)** - Complete endpoint documentation
- **[RAG Pipeline](docs/RAG_PIPELINE.md)** - AI tutor implementation details
- **[Adaptive Engine](docs/ADAPTIVE_ENGINE.md)** - Learning personalization logic
- **[Backend README](backend/README.md)** - Backend-specific setup & development
- **[Frontend README](frontend/README.md)** - Frontend-specific setup & development

## 🎯 Core User Flows

### Student Learning Flow
```
1. Login → View Dashboard
2. See Recommended Lesson (Adaptive)
3. Study Lesson Content
4. Take Practice Quiz
5. Chat with AI Tutor
6. View Progress Analytics
7. Receive Next Recommendation
```

### Teacher Workflow
```
1. Login → Teacher Dashboard
2. Generate Lesson Plan (AI)
3. Create Quiz (AI)
4. Assign to Class
5. View Class Analytics
6. Monitor Individual Progress
7. Identify Students at Risk
```

### Offline Student Flow
```
1. Download lessons offline
2. Study and complete quizzes (offline)
3. Store in IndexedDB
4. Come back online
5. Sync attempts automatically
6. Learning state updates
```

## 🔧 Development

### Backend Development
```bash
cd backend

# Install dependencies
pip install -e .

# Start server with auto-reload
uvicorn app.main:app --reload

# Run tests
pytest

# Run linting
black . && flake8 .
```

### Frontend Development
```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev

# Run linting
npm run lint
```

### Database Migrations
```bash
cd backend

# Create migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

## 📊 Key Endpoints

### Authentication
- `POST /auth/register` - Create account
- `POST /auth/login` - Login
- `GET /auth/me` - Current user

### Learning
- `GET /lessons` - List lessons
- `GET /lessons/next` - Recommended lesson
- `POST /assessments/{id}/attempts` - Submit quiz

### Tutor
- `POST /tutor/chat` - Send message to AI tutor
- `GET /tutor/chat-history` - Conversation history

### Analytics
- `GET /analytics/student/{id}` - Student metrics
- `GET /analytics/summary` - Dashboard summary

### Teacher Tools
- `POST /teacher/lesson-plan` - Generate lesson plan
- `POST /teacher/quiz` - Generate quiz
- `GET /teacher/class-analytics` - Class metrics

### Offline Sync
- `POST /offline-sync/batch` - Sync offline data
- `GET /offline-sync/status` - Sync status

Full API documentation: http://localhost:8000/docs

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest                              # Run all tests
pytest --cov=app                   # With coverage
pytest tests/test_adaptive_engine.py # Specific test
```

### Frontend Tests
```bash
cd frontend
npm run test
npm run test:coverage
```

## 📈 Performance

### Optimization Strategies
1. **Async Processing**: All DB operations are async
2. **Caching**: Redis for hot data (learning state, content)
3. **Background Jobs**: Celery for heavy computation
4. **Vector DB Indexing**: Qdrant HNSW algorithm for fast similarity search
5. **Pagination**: API endpoints support limit/offset

### Expected Performance
- API response time: < 200ms (p95)
- Tutor response time: 2-5 seconds (LLM latency)
- Search latency: < 100ms
- Database queries: < 50ms (with indexing)

## 🔐 Security

- **Password Hashing**: bcrypt with salt
- **JWT Tokens**: 30-minute expiration
- **RBAC**: Role-based access control
- **CORS**: Configurable origins
- **Input Validation**: Pydantic schemas
- **SQL Injection Protection**: SQLAlchemy ORM

## 🌍 Internationalization

### Bangla Support
- ✅ All UI text in Bangla & English
- ✅ NCTB curriculum content in Bangla
- ✅ Bilingual lesson generation
- ✅ Language-specific embeddings
- ✅ Bangla text processing

### Example: Bangla Tutor
```
Student: "বীজগণিত কী?"
Tutor: "বীজগণিত হল গণিতের একটি শাখা যা..."
```

## 🎨 Design System

### Colors
- **Primary**: Indigo (#4F46E5)
- **Secondary**: Emerald (#10B981)
- **Neutral**: Gray scale
- **Accent**: Orange (#F97316)

### Typography
- **Headings**: Inter (EN) + Noto Sans Bengali (BN)
- **Body**: Inter / System font
- **Mono**: Fira Code

### Components
- ShadCN UI base components
- Custom analytics charts
- Framer Motion animations
- Responsive grid system

## 📱 Mobile Support

- ✅ Responsive design (mobile-first)
- ✅ Touch-friendly UI
- ✅ Offline-first architecture
- ✅ Optimized for low-end devices
- ✅ Minimal data usage

## 🚢 Deployment

### Docker Deployment
```bash
docker-compose -f infra/docker-compose.yml up -d
```

### Cloud Deployment (Azure)
```bash
# See docs/ARCHITECTURE.md for cloud setup
# Includes Azure Container Registry, App Service, Database, etc.
```

## 🤝 Contributing

1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes with type hints
3. Run tests & linting
4. Commit: `git commit -m "feat: describe"`
5. Push and create PR

## 📝 License

Part of MillionX Bangladesh 2025 - AI Learning Companion initiative

## 🆘 Support

### Troubleshooting
- Check [Backend README](backend/README.md) for backend issues
- Check [Frontend README](frontend/README.md) for frontend issues
- Review [ARCHITECTURE.md](docs/ARCHITECTURE.md) for system design

### Common Issues

**Database Connection Error**
```bash
# Ensure PostgreSQL is running
docker ps | grep postgres

# Check logs
docker logs <postgres-container>
```

**Qdrant Connection Error**
```bash
# Verify Qdrant is running
curl http://localhost:6333/health

# Restart if needed
docker restart <qdrant-container>
```

**LLM API Error**
```bash
# Verify API keys in .env
echo $OPENAI_API_KEY

# Check rate limits and billing
# Visit https://platform.openai.com
```

## 🎯 Roadmap

### Phase 1 (Current)
- ✅ Core adaptive learning
- ✅ AI tutor with RAG
- ✅ Analytics dashboard
- ✅ Offline support

### Phase 2 (Q2 2025)
- 🔄 Video lessons
- 🔄 Group study features
- 🔄 Parent notifications
- 🔄 Advanced ML predictions

### Phase 3 (Q3 2025)
- 🔮 Real-time collaboration
- 🔮 Gamification system
- 🔮 Voice-based learning
- 🔮 Custom content upload

## 📞 Contact

**Project Lead**: LearnOS AI Team
**Email**: info@learnos.ai
**Website**: https://learnos.ai

---

**Built with ❤️ for Bangladesh's education**

"Learning should adapt to you, not the other way around."
