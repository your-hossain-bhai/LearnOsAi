"""FastAPI application entry point."""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import init_db
from app.routers import analytics, assessments, auth, lessons, offline_sync, profiles, teacher, tutor

# Lifespan context manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    try:
        await init_db()
    except Exception as e:
        print(f"⚠️  Warning: Database initialization failed: {e}")
        print("   Continuing without database. Some features will be limited.")
    
    # Initialize RAG engine with sample content
    try:
        from app.services.rag_engine import get_rag_engine
        rag_engine = await get_rag_engine()
        await rag_engine.ingest_sample_nctb_content()
    except Exception as e:
        print(f"⚠️  Warning: Could not initialize RAG engine: {e}")
    
    yield
    # Shutdown
    pass

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="LearnOS AI - Bangladesh Edition Backend",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(profiles.router)
app.include_router(lessons.router)
app.include_router(assessments.router)
app.include_router(tutor.router)
app.include_router(analytics.router)
app.include_router(teacher.router)
app.include_router(offline_sync.router)

# Health check
@app.get("/health")
async def health_check() -> dict:
    """Health check endpoint."""
    return {
        "status": "healthy",
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
    }

# Root endpoint
@app.get("/")
async def root() -> dict:
    """Root API endpoint."""
    return {
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "openapi_schema": "/openapi.json",
    }

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
    )
