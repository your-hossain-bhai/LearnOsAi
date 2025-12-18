#!/bin/bash
# LearnOS AI - One-Click Start Script for Linux/Mac
# This script starts the entire LearnOS AI platform using Docker

echo "========================================"
echo " LearnOS AI - Starting Platform..."
echo "========================================"
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "[ERROR] Docker is not running!"
    echo "Please start Docker and try again."
    exit 1
fi

echo "[OK] Docker is running"
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "[INFO] Creating .env from .env.example..."
    cp .env.example .env
    echo "[INFO] Please edit .env and add your API keys if you want AI features"
    echo "[INFO] Press Enter to continue with placeholder keys (app will work but AI tutor won't)"
    read -r
fi

echo "[INFO] Starting all services..."
echo ""
docker-compose up -d

if [ $? -ne 0 ]; then
    echo ""
    echo "[ERROR] Failed to start services!"
    echo "Check the error messages above."
    exit 1
fi

echo ""
echo "========================================"
echo " Services Starting..."
echo "========================================"
echo ""
echo "This will take 2-3 minutes on first run."
echo ""

# Wait for services to be healthy
echo "Waiting for services to be ready..."
sleep 10

echo ""
echo "========================================"
echo " LearnOS AI is Ready!"
echo "========================================"
echo ""
echo "Frontend:  http://localhost:3000"
echo "Backend:   http://localhost:8000"
echo "API Docs:  http://localhost:8000/docs"
echo ""
echo "Demo Login:"
echo "  Email:    student1@learnos.ai"
echo "  Password: password123"
echo ""
echo "To view logs:    docker-compose logs -f"
echo "To stop:         docker-compose down"
echo ""

# Try to open browser (works on most Linux/Mac systems)
if command -v xdg-open > /dev/null; then
    echo "Opening browser..."
    xdg-open http://localhost:3000 2>/dev/null &
elif command -v open > /dev/null; then
    echo "Opening browser..."
    open http://localhost:3000
else
    echo "Please open http://localhost:3000 in your browser"
fi

echo ""
echo "Setup complete! The platform is running."
