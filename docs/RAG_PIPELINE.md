# RAG Pipeline Documentation

## Overview

The RAG (Retrieval-Augmented Generation) pipeline powers the AI tutor by combining:
1. **Retrieval**: Vector similarity search in Qdrant
2. **Augmentation**: Context injection from retrieved documents
3. **Generation**: LLM-based response with context

## Architecture

```
User Query
    │
    ├─ Generate Embedding (OpenAI)
    │
    ├─ Search Qdrant for similar docs
    │
    ├─ Build RAG Context
    │   └─ Combine top-k documents
    │
    ├─ Prepare System Prompt
    │   └─ Customize for language (Bangla/English)
    │   └─ Add context
    │
    └─ Call LLM
        └─ OpenAI GPT-4
        └─ Google Gemini
        └─ Local Model (Llama)
```

## Components

### 1. Embedding Model

**Provider**: OpenAI Text Embedding 3 Large
- **Dimension**: 1536
- **Language**: Multilingual (supports Bangla, English, etc.)
- **Cost**: $0.02 per 1M input tokens

```python
embedding = await llm_client.get_embeddings("your text")
# Returns: [0.123, -0.456, 0.789, ...] (1536 floats)
```

### 2. Vector Database (Qdrant)

**Configuration**:
- URL: `http://localhost:6333`
- Collection: `learnos_content`
- Vector Size: 1536
- Distance Metric: Cosine Similarity

**Document Structure**:
```python
{
    "id": "math_algebra_001",
    "vector": [0.123, -0.456, ...],  # 1536 dimensions
    "payload": {
        "title": "Basic Algebra",
        "content": "Brief content snippet",
        "subject": "Math",
        "grade": 9,
        "bloom_level": "understand",
        "language": "en",
        "doc_type": "lesson"
    }
}
```

### 3. Context Building

```python
async def get_context_for_query(query, subject_id=None, top_k=3):
    # 1. Embed the query
    query_embedding = await llm_client.get_embeddings(query)
    
    # 2. Search Qdrant (vector similarity)
    results = await qdrant.search(
        collection="learnos_content",
        vector=query_embedding,
        limit=top_k
    )
    
    # 3. Extract documents from results
    documents = []
    for result in results:
        documents.append({
            "title": result.payload["title"],
            "content": result.payload["content"],
            "score": result.score  # Similarity: 0-1
        })
    
    # 4. Format as context string
    context = "\n\n".join([
        f"**{doc['title']}**\n{doc['content']}"
        for doc in documents
    ])
    
    return context
```

### 4. LLM Integration

#### System Prompt (Bangla)
```
আপনি LearnOS AI, একটি বন্ধুত্বপূর্ণ এবং সহায়ক শিক্ষা সহযোগী।
আপনার লক্ষ্য শিক্ষার্থীদের পাঠ বুঝতে এবং আত্মবিশ্বাস তৈরি করতে সহায়তা করা।

নির্দেশনা:
- ধাপে ধাপে ব্যাখ্যা দিন
- বাংলাদেশের শিক্ষা পাঠ্যক্রমের প্রসঙ্গ ব্যবহার করুন
- উৎসাহজনক এবং ইতিবাচক থাকুন
- উদাহরণ এবং বাস্তব জীবনের অ্যাপ্লিকেশন ব্যবহার করুন

প্রাসঙ্গিক শিক্ষা উপকরণ:
{rag_context}
```

#### System Prompt (English)
```
You are LearnOS AI, a friendly and supportive learning companion.
Your goal is to help students understand lessons and build confidence.

Guidelines:
- Explain step-by-step
- Use Bangladesh education curriculum context
- Be encouraging and positive
- Use examples and real-world applications

Relevant Learning Materials:
{rag_context}
```

### 5. Tutor Response Generation

```python
async def generate_tutor_response(
    student_message: str,
    student_language: str = "en",
    subject_id: int = None,
    include_rag: bool = True
) -> tuple[str, str]:
    
    # Get RAG context
    context = await get_context_for_query(
        student_message,
        subject_id,
        top_k=3
    )
    
    # Build system prompt with context
    system_prompt = build_system_prompt(
        student_language,
        context
    )
    
    # Call LLM
    response = await llm_client.generate_response(
        prompt=student_message,
        system_prompt=system_prompt,
        max_tokens=1000,
        temperature=0.7
    )
    
    return response, context
```

## Document Ingestion

### 1. NCTB Content Example

```python
await rag_engine.ingest_document(
    doc_id="math_algebra_basic",
    title="Basic Algebra - Equations",
    content="""
বীজগণিত হল গণিতের একটি শাখা যা অজানা পরিমাণের সাথে কাজ করে।

মূল ধারণা:
- চলক (Variables): x, y, z দ্বারা প্রকাশ করা হয়
- সমীকরণ (Equations): দুটি পক্ষ সমান চিহ্ন দ্বারা সংযুক্ত
- সমাধান: চলকের মান যা সমীকরণকে সত্য করে

উদাহরণ:
x + 5 = 12
x = 12 - 5 = 7
    """,
    metadata={
        "subject": "Math",
        "grade": 8,
        "bloom_level": "understand",
        "language": "bn"
    }
)
```

### 2. Teacher-Uploaded Content

```python
# Auto-index when teacher uploads lesson
async def upload_lesson_content(file, metadata):
    # Process file
    content = extract_text(file)
    
    # Ingest into RAG
    doc_id = await rag_engine.ingest_document(
        doc_id=f"teacher_{metadata['teacher_id']}_{uuid()}",
        title=metadata["title"],
        content=content,
        metadata={
            **metadata,
            "source": "teacher_upload",
            "created_at": datetime.now()
        }
    )
    
    # Link to lesson
    lesson.qdrant_doc_id = doc_id
```

## Search & Retrieval

### Vector Similarity Search

```python
# Find similar lessons
similar_docs = await rag_engine.search(
    query="photosynthesis light energy",
    top_k=5
)

# Results sorted by relevance score (0-1)
for doc in similar_docs:
    print(f"{doc['title']}: {doc['score']:.3f}")
```

### Filtering by Subject

```python
results = await rag_engine.search(
    query="quadratic equations",
    top_k=3,
    subject_filter="Math"
)
```

## Performance Optimization

### 1. Caching

```python
# Cache embeddings for frequently asked questions
embedding_cache = {
    "what is photosynthesis": [0.123, -0.456, ...],
    "how to solve quadratic": [0.789, 0.012, ...],
}

# Cache RAG contexts
context_cache = {
    "photosynthesis": "**Photosynthesis**\n6CO₂ + 6H₂O...",
}
```

### 2. Batch Processing

```python
# Batch embed documents during ingestion
documents = [...] # List of 100 lessons
embeddings = await llm_client.batch_embeddings(
    [doc.content for doc in documents]
)

# Ingest all at once
for doc, embedding in zip(documents, embeddings):
    qdrant.upsert(doc_id=doc.id, vector=embedding, ...)
```

### 3. Context Size Limits

```python
# Limit context to ~2000 tokens for performance
max_context_tokens = 2000
context_docs = results[:3]  # Top-3 documents

# Truncate long content
for doc in context_docs:
    doc['content'] = doc['content'][:500]  # First 500 chars
```

## Language Support

### Bangla Optimization

```python
# Special handling for Bangla text
system_prompt_bn = """
আপনি LearnOS AI...
বাংলায় উত্তর দিন।
"""

# Ensure embeddings support Bangla
embedding = await llm_client.get_embeddings("এটি একটি বাঙ্গালি প্রশ্ন")
```

### Code-Switching

```python
# Support mixed Bangla-English
student_input = "Photosynthesis কী? এটি কেন গুরুত্বপূর্ণ?"

# Detect language(s)
language = detect_language(student_input)  # ["en", "bn"]

# Respond in same language mix
response = "Photosynthesis হল উদ্ভিদের একটি প্রক্রিয়া..."
```

## Quality Metrics

### 1. Retrieval Quality

```python
# Mean Reciprocal Rank (MRR)
# Measures rank of first relevant result
mrr = 1 / rank_of_relevant_doc

# Precision@k
# % of top-k results that are relevant
precision_at_3 = relevant_count / 3

# NDCG (Normalized Discounted Cumulative Gain)
# Considers relevance scores and rank
```

### 2. Generation Quality

```python
# BLEU Score (for content relevance)
# ROUGE Score (for summary quality)
# Human evaluation (correctness, clarity, helpfulness)

# Track in analytics:
{
    "query": "...",
    "retrieved_docs": [...],
    "response": "...",
    "retrieval_quality": 0.85,
    "generation_quality": 0.92,
    "user_satisfaction": 0.88
}
```

## Troubleshooting

### Issue: Poor Retrieval

```
Solution:
1. Check document ingestion
2. Verify embedding quality
3. Review search parameters
4. Adjust top_k value

# Increase verbosity
search_results = await rag_engine.search(
    query="algebra",
    top_k=5,
    debug=True
)
# Shows similarity scores for all results
```

### Issue: Hallucination in Response

```
Solution:
1. Include more context
2. Use lower temperature (0.3-0.5)
3. Add explicit "Only use context" instruction
4. Fact-check with retrieval

# Stricter generation
response = await llm_client.generate_response(
    prompt=message,
    system_prompt=system_prompt,
    temperature=0.3,  # Lower = more deterministic
    max_tokens=500
)
```

### Issue: Language Switching

```
Solution:
1. Include language preference in system prompt
2. Test with language-specific documents
3. Use language-specific embeddings if needed

# Explicit language enforcement
system_prompt = f"""
Respond ONLY in {student_language}.
ছাত্র ভাষা: বাংলা
Student Language: Bengali
"""
```

## Future Enhancements

1. **Multi-Modal RAG**
   - Index images/diagrams
   - Support video content
   - OCR for textbook photos

2. **Dynamic Context**
   - Adjust context based on student level
   - Include example explanations
   - Add student's mistake patterns

3. **Semantic Search**
   - Search by intent, not keywords
   - "How do I solve this?" → retrieves solving methods
   - "Real-world example" → retrieves applications

4. **Fine-Tuning**
   - Fine-tune embeddings on NCTB curriculum
   - Fine-tune LLM on Bangla educational content
   - Custom model for Bangladesh context

5. **Knowledge Graph**
   - Link related concepts
   - Show concept dependencies
   - Suggest prerequisite lessons
