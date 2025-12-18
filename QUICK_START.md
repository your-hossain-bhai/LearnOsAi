# 🚀 LearnOS AI - Quick Reference Card

## ⚡ Start the Platform

### Windows
```cmd
start.bat
```
Or:
```cmd
docker-compose up -d
```

### Linux/Mac
```bash
./start.sh
```
Or:
```bash
docker-compose up -d
```

---

## 🌐 Access URLs

| Service | URL |
|---------|-----|
| **Frontend** | http://localhost:3000 |
| **Backend API** | http://localhost:8000 |
| **API Docs** | http://localhost:8000/docs |
| **Qdrant Dashboard** | http://localhost:6333/dashboard |

---

## 👤 Demo Accounts

```
Student:  student1@learnos.ai / password123
Teacher:  teacher1@learnos.ai / password123
Parent:   parent1@learnos.ai / password123
```

---

## 🛠️ Common Commands

### View Logs
```bash
docker-compose logs -f              # All services
docker-compose logs -f backend      # Backend only
docker-compose logs -f frontend     # Frontend only
```

### Stop Services
```bash
docker-compose down                 # Stop (keep data)
docker-compose down -v              # Stop and delete data
```

Or use:
```cmd
stop.bat    # Windows
./stop.sh   # Linux/Mac
```

### Restart a Service
```bash
docker-compose restart backend      # Restart backend
docker-compose restart frontend     # Restart frontend
```

### Check Status
```bash
docker-compose ps                   # See all services
docker stats                        # Resource usage
```

### Fresh Start
```bash
docker-compose down -v              # Remove everything
docker-compose up -d --build        # Rebuild and start
```

---

## 🐛 Troubleshooting

### Services won't start?
```bash
# Check Docker is running
docker info

# Check ports aren't in use
netstat -an | findstr "3000 8000 5432"  # Windows
lsof -i :3000,8000,5432                 # Mac/Linux

# View errors
docker-compose logs
```

### Frontend shows connection error?
```bash
# Check backend is running
curl http://localhost:8000/health

# Check backend logs
docker-compose logs backend
```

### Database issues?
```bash
# Reset database
docker-compose down -v
docker-compose up -d
```

### Out of disk space?
```bash
docker system prune -a --volumes
```

---

## 📚 Documentation

- **[DOCKER_RUN.md](DOCKER_RUN.md)** - Complete Docker guide
- **[README.md](README.md)** - Project overview
- **[DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md)** - All docs

---

## 🎯 Next Steps

1. Open http://localhost:3000
2. Login with demo account
3. Explore the platform
4. Check [DOCKER_RUN.md](DOCKER_RUN.md) for more details

---

**Need help?** See [DOCKER_RUN.md](DOCKER_RUN.md) for detailed troubleshooting.
