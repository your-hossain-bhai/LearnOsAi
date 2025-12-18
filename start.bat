@echo off
REM LearnOS AI - One-Click Start Script for Windows
REM This script starts the entire LearnOS AI platform using Docker

echo ========================================
echo  LearnOS AI - Starting Platform...
echo ========================================
echo.

REM Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker is not running!
    echo Please start Docker Desktop and try again.
    pause
    exit /b 1
)

echo [OK] Docker is running
echo.

REM Check if .env exists
if not exist .env (
    echo [INFO] Creating .env from .env.example...
    copy .env.example .env >nul
    echo [INFO] Please edit .env and add your API keys if you want AI features
    echo [INFO] Press any key to continue with placeholder keys (app will work but AI tutor won't)
    pause
)

echo [INFO] Starting all services...
echo.
docker-compose up -d

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Failed to start services!
    echo Check the error messages above.
    pause
    exit /b 1
)

echo.
echo ========================================
echo  Services Starting...
echo ========================================
echo.
echo This will take 2-3 minutes on first run.
echo.

REM Wait for services to be healthy
echo Waiting for services to be ready...
timeout /t 10 /nobreak >nul

echo.
echo ========================================
echo  LearnOS AI is Ready!
echo ========================================
echo.
echo Frontend:  http://localhost:3000
echo Backend:   http://localhost:8000
echo API Docs:  http://localhost:8000/docs
echo.
echo Demo Login:
echo   Email:    student1@learnos.ai
echo   Password: password123
echo.
echo To view logs:    docker-compose logs -f
echo To stop:         docker-compose down
echo.
echo Opening browser...
timeout /t 3 /nobreak >nul

REM Open browser
start http://localhost:3000

echo.
echo Press any key to exit this window...
pause >nul
