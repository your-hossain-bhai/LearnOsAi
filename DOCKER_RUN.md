# 🐳 Docker Quick Start Guide

Run the entire LearnOS AI platform with **one command**!

---

## ⚡ Quick Start (TL;DR)

```bash
# 1. Copy environment file
cp .env.example .env

# 2. Add your API keys to .env (optional for testing)
# Edit .env and add OPENAI_API_KEY and/or GOOGLE_API_KEY

# 3. Start everything
docker-compose up -d

# 4. Open your browser
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000/docs
```

**That's it!** 🎉

---

## 📋 Prerequisites

### Required Software
- **Docker Desktop** (Windows/Mac) or **Docker Engine** (Linux)
  - Download: https://www.docker.com/get-started
  - Version: 20.10+ recommended
- **Docker Compose** (included with Docker Desktop)
  - Version: 2.0+ recommended

### Verify Installation
```bash
docker --version
# Should show: Docker version 20.10.x or higher

docker-compose --version
# Should show: Docker Compose version 2.x.x or higher
```

---

## 🚀 Full Setup Instructions

### Step 1: Clone or Navigate to Repository
```bash
cd d:\learnos-ai
```

### Step 2: Configure Environment Variables
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your favorite editor
notepad .env  # Windows
# OR
nano .env     # Linux/Mac
```

**Required for AI features:**
- `OPENAI_API_KEY` - Get from https://platform.openai.com/api-keys
- `GOOGLE_API_KEY` - Get from https://makersuite.google.com/app/apikey

**For testing without AI:** The app will run with placeholder keys, but AI tutor features won't work.

### Step 3: Start All Services
```bash
# Production mode (optimized builds)
docker-compose up -d

# Development mode (with hot-reload)
docker-compose -f docker-compose.dev.yml up -d
```

**What happens:**
1. ✅ PostgreSQL starts on port 5432
2. ✅ Redis starts on port 6379
3. ✅ Qdrant vector DB starts on port 6333
4. ✅ Backend runs migrations and seeds demo data
5. ✅ Backend API starts on port 8000
6. ✅ Celery worker starts for background tasks
7. ✅ Frontend builds and starts on port 3000

**Wait time:** 1-3 minutes for first build

### Step 4: Verify Services
```bash
# Check all services are running
docker-compose ps

# Should show all services as "Up" or "healthy"
```

**Expected output:**
```
NAME                      STATUS
learnos_backend           Up (healthy)
learnos_celery_worker     Up
learnos_frontend          Up (healthy)
learnos_postgres          Up (healthy)
learnos_qdrant            Up (healthy)
learnos_redis             Up (healthy)
```

### Step 5: Access the Application

| Service | URL | Description |
|---------|-----|-------------|
| **Frontend** | http://localhost:3000 | Main application UI |
| **Backend API** | http://localhost:8000 | REST API |
| **API Docs** | http://localhost:8000/docs | Interactive Swagger UI |
| **Qdrant Dashboard** | http://localhost:6333/dashboard | Vector DB admin |
| **PostgreSQL** | localhost:5432 | Database (use any SQL client) |
| **Redis** | localhost:6379 | Cache (use RedisInsight) |

---

## 👥 Demo Accounts

The database is auto-seeded with demo users on first run:

### Students
```
Email: student1@learnos.ai
Password: password123
Role: Student
```

### Teachers
```
Email: teacher1@learnos.ai
Password: password123
Role: Teacher
```

### Parents
```
Email: parent1@learnos.ai
Password: password123
Role: Parent
```

---

## 🛠️ Common Commands

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f celery_worker

# Last 100 lines
docker-compose logs --tail=100 backend
```

### Stop Services
```bash
# Stop all (keeps data)
docker-compose down

# Stop and remove volumes (fresh start)
docker-compose down -v
```

### Restart a Service
```bash
# Restart backend only
docker-compose restart backend

# Rebuild and restart
docker-compose up -d --build backend
```

### Execute Commands Inside Containers
```bash
# Access backend shell
docker-compose exec backend bash

# Run migrations manually
docker-compose exec backend alembic upgrade head

# Access database
docker-compose exec postgres psql -U postgres -d learnos_ai

# Access Redis CLI
docker-compose exec redis redis-cli
```

### Fresh Start (Reset Everything)
```bash
# Stop and remove all containers, volumes, networks
docker-compose down -v

# Remove old images
docker-compose down --rmi all

# Start fresh
docker-compose up -d --build
```

---

## 🐛 Troubleshooting

### Problem: Services won't start
```bash
# Check Docker is running
docker info

# Check ports aren't already in use
netstat -an | findstr "3000 8000 5432 6379 6333"  # Windows
lsof -i :3000,8000,5432,6379,6333                 # Mac/Linux

# View error logs
docker-compose logs
```

### Problem: Frontend shows connection error
```bash
# Verify backend is healthy
curl http://localhost:8000/health

# Check backend logs
docker-compose logs backend

# Verify .env has correct NEXT_PUBLIC_API_URL
cat .env | grep NEXT_PUBLIC_API_URL
```

### Problem: Database connection failed
```bash
# Check PostgreSQL is healthy
docker-compose ps postgres

# Test database connection
docker-compose exec postgres pg_isready -U postgres

# View PostgreSQL logs
docker-compose logs postgres
```

### Problem: Out of disk space
```bash
# Clean up old Docker data
docker system prune -a --volumes

# Check disk usage
docker system df
```

### Problem: Port already in use
```bash
# Windows: Find process using port
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Mac/Linux: Find and kill process
lsof -ti:3000 | xargs kill -9
```

### Problem: Services stuck in "starting" state
```bash
# Check health check logs
docker inspect learnos_backend | grep -A 10 Health

# Force recreate containers
docker-compose up -d --force-recreate
```

---

## 🔄 Development Workflow

### Hot Reload (Development Mode)
```bash
# Use dev compose file for auto-reload on code changes
docker-compose -f docker-compose.dev.yml up -d

# Edit code in ./backend or ./frontend
# Changes auto-reload without rebuild
```

### Run Tests
```bash
# Backend tests
docker-compose exec backend pytest

# With coverage
docker-compose exec backend pytest --cov=app --cov-report=html
```

### Database Operations
```bash
# Create new migration
docker-compose exec backend alembic revision --autogenerate -m "description"

# Apply migrations
docker-compose exec backend alembic upgrade head

# Rollback one migration
docker-compose exec backend alembic downgrade -1

# Seed data again
docker-compose exec backend python scripts/seed_demo_data.py
```

### Access Database GUI
```bash
# Using psql
docker-compose exec postgres psql -U postgres -d learnos_ai

# Or use external tools:
# - pgAdmin: https://www.pgadmin.org/
# - DBeaver: https://dbeaver.io/
# - Connection: localhost:5432, postgres/postgres
```

---

## 📊 Monitoring

### Resource Usage
```bash
# Real-time stats
docker stats

# Specific containers
docker stats learnos_backend learnos_frontend
```

### Health Checks
```bash
# Check all health statuses
docker-compose ps

# Backend health endpoint
curl http://localhost:8000/health

# Frontend health (if implemented)
curl http://localhost:3000/api/health
```

---

## 🚀 Production Deployment

### Build for Production
```bash
# Build production images
docker-compose build --no-cache

# Tag images
docker tag learnos_backend:latest your-registry/learnos_backend:v1.0.0
docker tag learnos_frontend:latest your-registry/learnos_frontend:v1.0.0

# Push to registry
docker push your-registry/learnos_backend:v1.0.0
docker push your-registry/learnos_frontend:v1.0.0
```

### Production Checklist
- ✅ Set strong `SECRET_KEY` in `.env`
- ✅ Add real API keys (OPENAI_API_KEY, GOOGLE_API_KEY)
- ✅ Change default passwords (PostgreSQL, Redis)
- ✅ Configure SSL/TLS certificates
- ✅ Set up backup strategy for volumes
- ✅ Configure logging and monitoring
- ✅ Set resource limits in docker-compose
- ✅ Use production-grade reverse proxy (nginx, Traefik)

---

## 🗄️ Data Persistence

### Volumes
Docker volumes persist data across container restarts:

| Volume | Purpose | Location |
|--------|---------|----------|
| `postgres_data` | Database | `/var/lib/postgresql/data` |
| `redis_data` | Cache | `/data` |
| `qdrant_data` | Vectors | `/qdrant/storage` |

### Backup
```bash
# Backup PostgreSQL
docker-compose exec postgres pg_dump -U postgres learnos_ai > backup.sql

# Restore PostgreSQL
docker-compose exec -T postgres psql -U postgres learnos_ai < backup.sql

# Backup volumes
docker run --rm -v learnos_ai_postgres_data:/data -v $(pwd):/backup \
  alpine tar czf /backup/postgres_backup.tar.gz /data
```

---

## 🔒 Security Notes

### Default Credentials (CHANGE IN PRODUCTION!)
- PostgreSQL: `postgres` / `postgres`
- JWT Secret: `your-secret-key-change-in-production`

### Secure Your Deployment
```bash
# Generate strong secret key
openssl rand -hex 32

# Update .env with generated key
SECRET_KEY=<generated-key-here>

# Use Docker secrets (Docker Swarm/Kubernetes)
# Or environment-specific .env files
```

---

## 📚 Additional Resources

- **Backend API Docs**: http://localhost:8000/docs
- **Frontend README**: [frontend/README.md](frontend/README.md)
- **Backend README**: [backend/README.md](backend/README.md)
- **Architecture**: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- **Docker Docs**: https://docs.docker.com/
- **Docker Compose**: https://docs.docker.com/compose/

---

## 🎯 Next Steps

After starting the platform:

1. **Explore the UI** → http://localhost:3000
2. **Test the API** → http://localhost:8000/docs
3. **Login with demo account** → student1@learnos.ai / password123
4. **Try AI Tutor** → Student Dashboard → Tutor Chat
5. **Check Analytics** → Student Dashboard → Progress
6. **Generate Content** → Teacher Dashboard → AI Tools

---

## ❓ Need Help?

### Quick Checks
1. Is Docker running? → `docker info`
2. Are all services healthy? → `docker-compose ps`
3. Any error logs? → `docker-compose logs`

### Common Issues
- **Port conflicts** → Stop other services using ports 3000, 8000, 5432, 6379, 6333
- **Out of memory** → Increase Docker memory in Docker Desktop settings
- **Build errors** → Clear cache: `docker-compose build --no-cache`
- **Database errors** → Reset: `docker-compose down -v && docker-compose up -d`

### Documentation
- [COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md) - What was built
- [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md) - All docs
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Complete overview

---

**Happy Learning! 🚀📚**
