"""RAG (Retrieval-Augmented Generation) engine for tutor functionality."""
from typing import Optional

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from app.config import settings
from app.services.llm_client import get_llm_client


class RAGEngine:
    """Vector database and RAG pipeline for learning content."""

    def __init__(self):
        """Initialize Qdrant client."""
        self.client = QdrantClient(
            url=settings.QDRANT_URL,
            api_key=settings.QDRANT_API_KEY if settings.QDRANT_API_KEY else None,
        )
        self.collection_name = "learnos_content"
        self._ensure_collection()

    def _ensure_collection(self) -> None:
        """Ensure the collection exists."""
        try:
            self.client.get_collection(self.collection_name)
        except Exception:
            # Collection doesn't exist, create it
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
            )

    async def ingest_document(
        self,
        doc_id: str,
        title: str,
        content: str,
        metadata: Optional[dict] = None,
    ) -> str:
        """Ingest a document into the vector database."""
        llm = await get_llm_client()
        
        # Get embeddings for the content
        embedding = await llm.get_embeddings(content)
        
        # Prepare metadata
        doc_metadata = {
            "title": title,
            "content": content[:500],  # Store snippet
            "doc_type": metadata.get("doc_type", "lesson") if metadata else "lesson",
            "subject": metadata.get("subject", "") if metadata else "",
            **(metadata or {}),
        }
        
        # Upsert to Qdrant
        point = PointStruct(
            id=hash(doc_id) % (10 ** 9),  # Convert to positive int
            vector=embedding,
            payload=doc_metadata,
        )
        
        self.client.upsert(
            collection_name=self.collection_name,
            points=[point],
        )
        
        return doc_id

    async def search(
        self,
        query: str,
        top_k: int = 3,
        subject_filter: Optional[str] = None,
    ) -> list[dict]:
        """Search for relevant documents."""
        llm = await get_llm_client()
        
        # Get query embedding
        query_embedding = await llm.get_embeddings(query)
        
        # Search in Qdrant
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=top_k,
        )
        
        # Extract results
        documents = []
        for result in results:
            doc = {
                "id": str(result.id),
                "score": result.score,
                "title": result.payload.get("title", ""),
                "content": result.payload.get("content", ""),
                "subject": result.payload.get("subject", ""),
                "doc_type": result.payload.get("doc_type", ""),
            }
            
            # Filter by subject if provided
            if subject_filter is None or doc["subject"] == subject_filter:
                documents.append(doc)
        
        return documents

    async def get_context_for_query(
        self,
        query: str,
        subject_id: Optional[int] = None,
        top_k: int = 3,
    ) -> str:
        """Get context string for LLM from relevant documents."""
        # Search for relevant documents
        results = await self.search(query, top_k=top_k)
        
        # Build context
        context_parts = []
        for doc in results:
            if doc["content"]:
                context_parts.append(f"**{doc['title']}**\n{doc['content']}")
        
        return "\n\n".join(context_parts) if context_parts else "No relevant content found."

    async def generate_tutor_response(
        self,
        student_message: str,
        student_language: str = "en",
        subject_id: Optional[int] = None,
        include_rag: bool = True,
    ) -> tuple[str, str]:
        """Generate tutor response with RAG context."""
        llm = await get_llm_client()
        
        # Get RAG context if enabled
        context = ""
        if include_rag:
            context = await self.get_context_for_query(student_message, subject_id)
        
        # Prepare system prompt based on language
        if student_language == "bn":
            system_prompt = """আপনি LearnOS AI, একটি বন্ধুত্বপূর্ণ এবং সহায়ক শিক্ষা সহযোগী।
আপনার লক্ষ্য শিক্ষার্থীদের পাঠ বুঝতে এবং আত্মবিশ্বাস তৈরি করতে সহায়তা করা।
- ধাপে ধাপে ব্যাখ্যা দিন
- বাংলাদেশের শিক্ষা পাঠ্যক্রমের প্রসঙ্গ ব্যবহার করুন
- উৎসাহজনক এবং ইতিবাচক থাকুন
- উদাহরণ এবং বাস্তব জীবনের অ্যাপ্লিকেশন ব্যবহার করুন"""
        else:
            system_prompt = """You are LearnOS AI, a friendly and supportive learning companion.
Your goal is to help students understand lessons and build confidence.
- Explain step-by-step
- Use Bangladesh education curriculum context
- Be encouraging and positive
- Use examples and real-world applications"""

        if context:
            system_prompt += f"\n\nRelevant learning materials:\n{context}"

        # Generate response
        response = await llm.generate_response(
            student_message,
            system_prompt,
            max_tokens=1000,
            temperature=0.7,
        )
        
        return response, context

    async def ingest_sample_nctb_content(self) -> None:
        """Ingest sample NCTB-style content for demonstration."""
        sample_documents = [
            {
                "id": "math_algebra_basic",
                "title": "Basic Algebra - Equations",
                "content": """বীজগণিত হল গণিতের একটি শাখা যা অজানা পরিমাণের সাথে কাজ করে।

মূল ধারণা:
- চলক (Variables): x, y, z দ্বারা প্রকাশ করা হয়
- সমীকরণ (Equations): দুটি পক্ষ সমান চিহ্ন দ্বারা সংযুক্ত
- সমাধান: চলকের মান যা সমীকরণকে সত্য করে

উদাহরণ:
x + 5 = 12
x = 12 - 5 = 7

সহজ নিয়মগুলি:
1. একই অপারেশন উভয় পাশে করুন
2. চলকটি আলাদা করুন
3. সমাধান যাচাই করুন""",
                "metadata": {
                    "subject": "Math",
                    "grade": 8,
                    "bloom_level": "understand",
                    "language": "bn",
                },
            },
            {
                "id": "science_photosynthesis",
                "title": "Photosynthesis - Process of Life",
                "content": """Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to create oxygen and energy.

Key Equation:
6CO₂ + 6H₂O + light energy → C₆H₁₂O₆ + 6O₂

Stages:
1. Light-dependent reactions (in thylakoid)
   - Occur in sunlight
   - Produce ATP and NADPH
   - Release oxygen as byproduct

2. Light-independent reactions (Calvin Cycle)
   - Occur in stroma
   - Use ATP and NADPH
   - Produce glucose

Importance:
- Produces oxygen for respiration
- Creates glucose for energy
- Forms basis of food chain
- Critical for carbon cycle""",
                "metadata": {
                    "subject": "Biology",
                    "grade": 9,
                    "bloom_level": "understand",
                    "language": "en",
                },
            },
            {
                "id": "english_shakespeare",
                "title": "Shakespeare and Elizabethan Drama",
                "content": """William Shakespeare (1564-1616) was an English playwright and poet during the Elizabethan era.

Major Works:
Tragedies: Hamlet, Macbeth, Othello, King Lear
Comedies: A Midsummer Night's Dream, The Tempest
Histories: Henry V, Richard III

Key Themes:
- Ambition and power
- Love and jealousy
- Betrayal and revenge
- Fate vs. free will

Literary Devices:
- Iambic pentameter (10 syllables per line)
- Metaphors and similes
- Dramatic irony
- Soliloquies

Impact:
- Shaped English language (invented many words)
- Influenced literature and drama
- Universal themes resonate across time""",
                "metadata": {
                    "subject": "English",
                    "grade": 10,
                    "bloom_level": "analyze",
                    "language": "en",
                },
            },
        ]
        
        for doc in sample_documents:
            await self.ingest_document(
                doc["id"],
                doc["title"],
                doc["content"],
                doc.get("metadata"),
            )


# Global RAG engine instance
rag_engine: Optional[RAGEngine] = None


async def get_rag_engine() -> RAGEngine:
    """Get or create RAG engine."""
    global rag_engine
    if rag_engine is None:
        rag_engine = RAGEngine()
    return rag_engine
