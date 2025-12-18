"""Tests for RAG engine."""
import pytest

from app.services.rag_engine import RAGEngine


@pytest.fixture
async def rag_engine():
    """Create RAG engine for testing."""
    return RAGEngine()


@pytest.mark.asyncio
async def test_ingest_document(rag_engine):
    """Test document ingestion."""
    doc_id = await rag_engine.ingest_document(
        "test_doc_1",
        "Test Lesson",
        "This is test content about mathematics",
        {"subject": "Math", "grade": 9},
    )
    
    assert doc_id == "test_doc_1"


@pytest.mark.asyncio
async def test_search_documents(rag_engine):
    """Test document search."""
    # Ingest test document
    await rag_engine.ingest_document(
        "test_doc_1",
        "Algebra",
        "Algebra is the study of mathematical symbols",
        {"subject": "Math"},
    )
    
    # Search
    results = await rag_engine.search("algebra")
    
    assert len(results) > 0


@pytest.mark.asyncio
async def test_tutor_response_generation(rag_engine):
    """Test tutor response generation."""
    # Ingest content
    await rag_engine.ingest_document(
        "test_doc_1",
        "Math Basics",
        "Mathematics includes algebra, geometry, and calculus",
        {"subject": "Math"},
    )
    
    # Generate response
    response, context = await rag_engine.generate_tutor_response(
        "What is algebra?",
        "en",
        None,
        True,
    )
    
    assert isinstance(response, str)
    assert len(response) > 0
