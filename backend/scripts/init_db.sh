#!/bin/bash
# Run database seeding and NCTB content ingestion

set -e  # Exit on error

echo "=================================================="
echo "  LearnOS AI - Database Initialization"
echo "=================================================="
echo ""

# Wait for database to be ready
echo "⏳ Waiting for database to be ready..."
sleep 5

# Run database migrations
echo "🔄 Running database migrations..."
alembic upgrade head

if [ $? -eq 0 ]; then
    echo "✅ Migrations completed successfully"
else
    echo "❌ Migration failed"
    exit 1
fi

echo ""

# Seed demo data
echo "🌱 Seeding demo data..."
python scripts/seed_demo_data.py

if [ $? -eq 0 ]; then
    echo "✅ Demo data seeded successfully"
else
    echo "⚠️  Demo data seeding failed (non-fatal)"
fi

echo ""

# Ingest NCTB content
echo "📚 Ingesting NCTB content..."
python scripts/ingest_sample_nctb.py

if [ $? -eq 0 ]; then
    echo "✅ NCTB content ingested successfully"
else
    echo "⚠️  NCTB content ingestion failed (non-fatal)"
    echo "ℹ️  Make sure Qdrant is running"
fi

echo ""
echo "=================================================="
echo "  ✅ Database initialization complete!"
echo "=================================================="
echo ""
