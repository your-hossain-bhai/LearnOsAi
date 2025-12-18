#!/bin/bash
# Setup script for LearnOS AI Backend

set -e

echo "🚀 Setting up LearnOS AI Backend..."

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $python_version"

# Install dependencies
echo "📦 Installing dependencies..."
pip install -e .

# Create .env if doesn't exist
if [ ! -f .env ]; then
    echo "📋 Creating .env from .env.example..."
    cp .env.example .env
    echo "⚠️  Please edit .env with your API keys"
else
    echo "✓ .env already exists"
fi

# Start services
echo "🐳 Starting Docker services..."
docker-compose -f ../infra/docker-compose.dev.yml up -d

# Wait for database
echo "⏳ Waiting for PostgreSQL..."
sleep 5

# Run migrations
echo "🗄️  Running database migrations..."
alembic upgrade head

# Seed data
echo "🌱 Seeding demo data..."
python scripts/seed_demo_data.py

# Ingest NCTB content
echo "📚 Ingesting NCTB content..."
python scripts/ingest_sample_nctb.py

echo ""
echo "✅ Setup complete!"
echo ""
echo "📚 Next steps:"
echo "1. Update .env with your API keys"
echo "2. Start the backend: uvicorn app.main:app --reload"
echo "3. Visit API docs: http://localhost:8000/docs"
echo ""
