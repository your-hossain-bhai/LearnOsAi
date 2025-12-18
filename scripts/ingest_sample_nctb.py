"""Ingest NCTB content into Qdrant for RAG."""
import asyncio

from app.services.rag_engine import RAGEngine


async def ingest_nctb_content():
    """Ingest sample NCTB content."""
    rag_engine = RAGEngine()

    # Sample NCTB content
    documents = [
        {
            "id": "math_quadratic",
            "title": "দ্বিঘাত সমীকরণ (Quadratic Equations)",
            "content": """
আকৃতি: ax² + bx + c = 0, যেখানে a ≠ 0

সমাধানের সূত্র:
x = [-b ± √(b² - 4ac)] / 2a

উদাহরণ:
2x² - 5x + 3 = 0

a = 2, b = -5, c = 3
b² - 4ac = 25 - 24 = 1
x = [5 ± 1] / 4
x = 1.5 or x = 1

বৈশিষ্ট্য:
- সর্বোচ্চ ঘাত 2
- সর্বোচ্চ 2টি সমাধান
- গ্রাফ একটি প্যারাবোলা
""",
            "metadata": {
                "subject": "Mathematics",
                "grade": "9-10",
                "topic": "Algebra",
                "difficulty": "medium",
            },
        },
        {
            "id": "science_cell_division",
            "title": "কোষ বিভাজন (Cell Division)",
            "content": """
কোষ বিভাজনের প্রক্রিয়া:

1. মাইটোসিস (Mitosis) - সমান বিভাজন
   - পর্যায়: Prophase, Metaphase, Anaphase, Telophase
   - ফলাফল: 2টি সমান কন্যা কোষ
   - ব্যবহার: বৃদ্ধি এবং মেরামত

2. মিয়োসিস (Meiosis) - হ্রাসকারী বিভাজন
   - দুটি বিভাজন পর্যায়
   - ফলাফল: 4টি হ্যাপ্লয়েড কোষ
   - ব্যবহার: যৌন প্রজনন

গুরুত্ব:
- জীবের বৃদ্ধি
- টিস্যু মেরামত
- প্রজনন
""",
            "metadata": {
                "subject": "Biology",
                "grade": "9-10",
                "topic": "Cell Biology",
                "difficulty": "medium",
            },
        },
        {
            "id": "english_literary_devices",
            "title": "Literary Devices in English Literature",
            "content": """
Key Literary Devices:

1. Metaphor - Direct comparison without 'like' or 'as'
   Example: "Life is a journey"

2. Simile - Comparison using 'like' or 'as'
   Example: "He is as brave as a lion"

3. Personification - Giving human qualities to non-human things
   Example: "The wind whispered through the trees"

4. Alliteration - Repetition of initial consonant sounds
   Example: "Peter Piper picked a peck of pickled peppers"

5. Hyperbole - Extreme exaggeration
   Example: "I'm so hungry I could eat a horse"

6. Irony - Expression of meaning using language that normally signifies the opposite
   Types: Verbal, Situational, Dramatic

Usage in Literature:
- Creates vivid imagery
- Enhances emotional impact
- Makes writing more engaging
""",
            "metadata": {
                "subject": "English",
                "grade": "9-10",
                "topic": "Literary Analysis",
                "difficulty": "medium",
            },
        },
        {
            "id": "ict_python_basics",
            "title": "Python Programming Basics",
            "content": """
Python Basic Concepts:

1. Variables and Data Types
   - int: integers (5, -10, 0)
   - float: decimals (3.14, -2.5)
   - str: text ("Hello", 'World')
   - bool: True/False

2. Basic Syntax
   x = 10           # Assignment
   y = x + 5        # Arithmetic
   print(y)         # Output: 15

3. Control Structures
   if x > 10:
       print("Greater")
   else:
       print("Less")

4. Loops
   for i in range(5):
       print(i)     # Prints 0 to 4

5. Functions
   def greet(name):
       return f"Hello {name}"

6. Lists
   numbers = [1, 2, 3, 4, 5]
   print(numbers[0])  # 1

Applications:
- Web development
- Data analysis
- Automation
- Machine learning
""",
            "metadata": {
                "subject": "ICT",
                "grade": "9-10",
                "topic": "Programming",
                "difficulty": "beginner",
            },
        },
    ]

    # Ingest documents
    for doc in documents:
        await rag_engine.ingest_document(
            doc["id"],
            doc["title"],
            doc["content"],
            doc.get("metadata"),
        )
        print(f"✅ Ingested: {doc['title']}")

    print("\n✅ All NCTB content ingested successfully!")


if __name__ == "__main__":
    asyncio.run(ingest_nctb_content())
