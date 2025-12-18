@echo off
REM Run database seeding and NCTB content ingestion (Windows)

echo ==================================================
echo   LearnOS AI - Database Initialization
echo ==================================================
echo.

REM Wait for database to be ready
echo Waiting for database to be ready...
timeout /t 5 /nobreak >nul

REM Run database migrations
echo Running database migrations...
alembic upgrade head

if %errorlevel% neq 0 (
    echo Migration failed
    exit /b 1
)

echo Migrations completed successfully
echo.

REM Seed demo data
echo Seeding demo data...
python scripts\seed_demo_data.py

if %errorlevel% neq 0 (
    echo Demo data seeding failed (non-fatal)
)

echo.

REM Ingest NCTB content
echo Ingesting NCTB content...
python scripts\ingest_sample_nctb.py

if %errorlevel% neq 0 (
    echo NCTB content ingestion failed (non-fatal)
    echo Make sure Qdrant is running
)

echo.
echo ==================================================
echo   Database initialization complete!
echo ==================================================
echo.
