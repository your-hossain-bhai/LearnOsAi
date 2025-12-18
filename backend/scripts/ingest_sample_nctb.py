"""Ingest NCTB-like content into Qdrant for RAG."""
import asyncio
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.services.rag_engine import RAGEngine


async def ingest_nctb_content():
    """Ingest comprehensive sample NCTB content."""
    print("📚 Starting NCTB content ingestion...")
    
    try:
        rag_engine = RAGEngine()
        print("✅ RAG Engine initialized")
    except Exception as e:
        print(f"❌ Failed to initialize RAG Engine: {e}")
        print("ℹ️  Make sure Qdrant is running (docker-compose up qdrant)")
        return

    # Comprehensive NCTB content covering multiple subjects and grades
    documents = [
        # ===== MATHEMATICS =====
        {
            "id": "math_algebra_basics",
            "title": "বীজগণিত মৌলিক ধারণা (Algebra Basics)",
            "content": """
বীজগণিত হলো গণিতের একটি শাখা যেখানে চলক ব্যবহার করা হয়।

মূল ধারণা:
• চলক (Variable): x, y, z - যার মান পরিবর্তনশীল
• ধ্রুবক (Constant): সংখ্যা যার মান স্থির (2, 5, -3)
• সমীকরণ (Equation): সমতা চিহ্ন (=) সহ গাণিতিক বাক্য

উদাহরণ:
2x + 5 = 11
সমাধান: 2x = 11 - 5 = 6
       x = 6/2 = 3

মূল নিয়ম:
1. উভয় পক্ষে একই রাশি যোগ/বিয়োগ করা যায়
2. উভয় পক্ষকে একই সংখ্যা দিয়ে গুণ/ভাগ করা যায়
3. সমীকরণ সমাধানের লক্ষ্য: চলকের মান বের করা

অনুশীলন:
- 3x - 7 = 8
- 5y + 2 = 17
- 4z / 2 = 10
""",
            "metadata": {
                "subject": "Mathematics",
                "grade": "8-9",
                "topic": "Algebra",
                "difficulty": "beginner",
                "language": "bn-en",
            },
        },
        {
            "id": "math_quadratic",
            "title": "দ্বিঘাত সমীকরণ (Quadratic Equations)",
            "content": """
দ্বিঘাত সমীকরণের আকৃতি: ax² + bx + c = 0, যেখানে a ≠ 0

সমাধানের সূত্র:
x = [-b ± √(b² - 4ac)] / 2a

যেখানে:
• b² - 4ac কে বিভেদক (Discriminant) বলে
• যদি b² - 4ac > 0: দুটি বাস্তব ভিন্ন সমাধান
• যদি b² - 4ac = 0: একটি বাস্তব সমাধান (দুটি সমান)
• যদি b² - 4ac < 0: কোন বাস্তব সমাধান নেই

উদাহরণ 1:
2x² - 5x + 3 = 0
a = 2, b = -5, c = 3
b² - 4ac = 25 - 24 = 1
x = [5 ± 1] / 4
x = 1.5 বা x = 1

উদাহরণ 2 (বাংলা সমস্যা):
একটি আয়তক্ষেত্রের দৈর্ঘ্য প্রস্থের দ্বিগুণ। ক্ষেত্রফল 50 বর্গমিটার। প্রস্থ কত?
সমাধান: ধরি প্রস্থ = x, দৈর্ঘ্য = 2x
x × 2x = 50
2x² = 50
x² = 25
x = 5 মিটার

বৈশিষ্ট্য:
- সর্বোচ্চ ঘাত 2
- সর্বোচ্চ 2টি সমাধান
- গ্রাফ একটি প্যারাবোলা (parabola)
""",
            "metadata": {
                "subject": "Mathematics",
                "grade": "9-10",
                "topic": "Algebra",
                "difficulty": "medium",
                "language": "bn-en",
            },
        },
        {
            "id": "math_pythagorean",
            "title": "পিথাগোরাসের উপপাদ্য (Pythagorean Theorem)",
            "content": """
পিথাগোরাসের উপপাদ্য: সমকোণী ত্রিভুজে, অতিভুজের বর্গ অন্য দুই বাহুর বর্গের সমষ্টির সমান।

সূত্র: a² + b² = c²

যেখানে:
• a, b = ভূমি এবং লম্ব (legs)
• c = অতিভুজ (hypotenuse) - সমকোণের বিপরীত বাহু

উদাহরণ 1:
ভূমি = 3 সেমি, লম্ব = 4 সেমি
অতিভুজ = √(3² + 4²) = √(9 + 16) = √25 = 5 সেমি

উদাহরণ 2 (বাস্তব জীবন):
একটি 10 মিটার লম্বা মই দেয়াল থেকে 6 মিটার দূরে রাখা।
মই দেয়ালে কত উঁচুতে পৌঁছাবে?

সমাধান:
h² + 6² = 10²
h² = 100 - 36 = 64
h = 8 মিটার

প্রয়োগ:
- দূরত্ব নির্ণয়
- উচ্চতা নির্ণয়
- স্থাপত্য ও নির্মাণ কাজে
- GPS ও নেভিগেশনে

বিখ্যাত পিথাগোরিয়ান ট্রিপলেট:
(3, 4, 5), (5, 12, 13), (8, 15, 17)
""",
            "metadata": {
                "subject": "Mathematics",
                "grade": "8-10",
                "topic": "Geometry",
                "difficulty": "medium",
                "language": "bn-en",
            },
        },

        # ===== SCIENCE =====
        {
            "id": "science_photosynthesis",
            "title": "সালোকসংশ্লেষণ (Photosynthesis)",
            "content": """
সালোকসংশ্লেষণ: উদ্ভিদ সূর্যালোক ব্যবহার করে খাদ্য তৈরি করে।

রাসায়নিক সমীকরণ:
6CO₂ + 6H₂O + সূর্যালোক → C₆H₁₂O₆ + 6O₂
কার্বন ডাই অক্সাইড + পানি + আলো → গ্লুকোজ + অক্সিজেন

প্রয়োজনীয় উপাদান:
1. সূর্যালোক (আলো শক্তি)
2. পানি (মাটি থেকে শোষিত)
3. কার্বন ডাই অক্সাইড (বাতাস থেকে)
4. ক্লোরোফিল (পাতার সবুজ রঞ্জক)

প্রক্রিয়া:
স্থান: পাতার মেসোফিল কোষে অবস্থিত ক্লোরোপ্লাস্টে
সময়: শুধু দিনে (সূর্যালোক আছে)

দুটি পর্যায়:
1. আলোক পর্যায় (Light Reaction):
   - সূর্যালোক শোষণ
   - পানি ভেঙে H⁺ এবং O₂ তৈরি
   - ATP ও NADPH উৎপাদন

2. অন্ধকার পর্যায় (Dark Reaction/Calvin Cycle):
   - CO₂ থেকে গ্লুকোজ তৈরি
   - ATP শক্তি ব্যবহার করে

গুরুত্ব:
• উদ্ভিদের খাদ্য উৎপাদন
• অক্সিজেন সরবরাহ (প্রাণীদের জন্য)
• বায়ুমণ্ডলে CO₂ ভারসাম্য রক্ষা
• খাদ্য শৃঙ্খলের ভিত্তি

মনে রাখার টিপস:
"Green leaves catch sunlight, eat CO₂, drink water, make food, breathe out O₂"
""",
            "metadata": {
                "subject": "Biology",
                "grade": "8-10",
                "topic": "Plant Biology",
                "difficulty": "medium",
                "language": "bn-en",
            },
        },
        {
            "id": "science_cell_division",
            "title": "কোষ বিভাজন (Cell Division)",
            "content": """
কোষ বিভাজন: একটি মাতৃ কোষ বিভক্ত হয়ে নতুন কোষ সৃষ্টি।

দুই ধরনের কোষ বিভাজন:

1. মাইটোসিস (Mitosis) - সমান বিভাজন
   উদ্দেশ্য: বৃদ্ধি, মেরামত, পুনর্জনন
   
   পর্যায়সমূহ:
   a) প্রোফেজ (Prophase): ক্রোমোজোম ঘন হয়
   b) মেটাফেজ (Metaphase): ক্রোমোজোম মাঝখানে সারিবদ্ধ
   c) অ্যানাফেজ (Anaphase): ক্রোমোজোম দুই মেরুতে চলে যায়
   d) টেলোফেজ (Telophase): নতুন নিউক্লিয়াস গঠন
   
   ফলাফল: 2টি সমান কন্যা কোষ (diploid)
   ক্রোমোজোম সংখ্যা: মাতৃ কোষের সমান (2n → 2n + 2n)

2. মিয়োসিস (Meiosis) - হ্রাসকারী বিভাজন
   উদ্দেশ্য: যৌন প্রজনন, গ্যামেট (শুক্রাণু/ডিম্বাণু) তৈরি
   
   বৈশিষ্ট্য:
   - দুটি ধাপে বিভাজন (Meiosis I এবং II)
   - ক্রসিং ওভার (জিনগত বৈচিত্র্য)
   
   ফলাফল: 4টি হ্যাপ্লয়েড কোষ
   ক্রোমোজোম সংখ্যা: মাতৃ কোষের অর্ধেক (2n → n + n + n + n)

তুলনা:
┌─────────────┬──────────────┬──────────────┐
│ বৈশিষ্ট্য   │ মাইটোসিস    │ মিয়োসিস     │
├─────────────┼──────────────┼──────────────┤
│ বিভাজন     │ একবার        │ দুইবার       │
│ কন্যা কোষ   │ 2টি         │ 4টি          │
│ ক্রোমোজোম  │ সমান (2n)    │ অর্ধেক (n)   │
│ ব্যবহার     │ বৃদ্ধি       │ প্রজনন       │
└─────────────┴──────────────┴──────────────┘

গুরুত্ব:
• জীবের বৃদ্ধি ও বিকাশ
• ক্ষত মেরামত
• যৌন প্রজনন
• জিনগত বৈচিত্র্য সৃষ্টি
""",
            "metadata": {
                "subject": "Biology",
                "grade": "9-10",
                "topic": "Cell Biology",
                "difficulty": "medium",
                "language": "bn-en",
            },
        },
        {
            "id": "science_newtons_laws",
            "title": "নিউটনের গতির সূত্র (Newton's Laws of Motion)",
            "content": """
স্যার আইজাক নিউটনের তিনটি গতির সূত্র:

প্রথম সূত্র (জড়তার সূত্র):
"কোনো বস্তু স্থির থাকলে স্থিরই থাকবে, এবং গতিশীল থাকলে সমবেগে সরলরেখায় চলতে থাকবে, যতক্ষণ না বাহ্যিক বল প্রয়োগ হয়।"

উদাহরণ:
- গাড়ি হঠাৎ ব্রেক করলে যাত্রী সামনে ঝুঁকে পড়ে
- টেবিল ক্লথ টান দিলে থালা যায়গায় থাকে

দ্বিতীয় সূত্র (ত্বরণের সূত্র):
F = ma
বল = ভর × ত্বরণ

যেখানে:
• F = বল (Force) - নিউটন (N)
• m = ভর (Mass) - কিলোগ্রাম (kg)  
• a = ত্বরণ (Acceleration) - m/s²

উদাহরণ:
একটি 5 kg বস্তুকে 2 m/s² ত্বরণে চালাতে কত বল লাগবে?
F = 5 × 2 = 10 N

তৃতীয় সূত্র (ক্রিয়া-প্রতিক্রিয়া সূত্র):
"প্রতিটি ক্রিয়ার সমান ও বিপরীত প্রতিক্রিয়া আছে।"

উদাহরণ:
- রকেট উৎক্ষেপণ: গ্যাস নিচে (ক্রিয়া) → রকেট উপরে (প্রতিক্রিয়া)
- নৌকায় লাফ: পা পেছনে ঠেলে (ক্রিয়া) → নৌকা সামনে যায় (প্রতিক্রিয়া)
- হাঁটা: পা মাটি পেছনে ঠেলে → শরীর সামনে এগোয়

প্রয়োগ:
• গাড়ির ইঞ্জিন ডিজাইন
• রকেট বিজ্ঞান
• খেলাধুলা (ক্রিকেট বল, ফুটবল)
• বিমান চালনা

মনে রাখার টিপস:
1st: জড়তা - "আরাম পেলে নড়তে চায় না"
2nd: F=ma - "বড় জিনিস চালাতে বেশি শক্তি"
3rd: "ঠেললে ঠেলে দেয়"
""",
            "metadata": {
                "subject": "Physics",
                "grade": "9-10",
                "topic": "Mechanics",
                "difficulty": "medium",
                "language": "bn-en",
            },
        },

        # ===== ENGLISH =====
        {
            "id": "english_parts_of_speech",
            "title": "Parts of Speech - পদের প্রকারভেদ",
            "content": """
English grammar এর 8টি মূল Part of Speech:

1. Noun (বিশেষ্য) - নাম
   Person: Rahim, teacher, doctor
   Place: Dhaka, school, park
   Thing: book, pen, computer
   Idea: happiness, freedom, love

2. Pronoun (সর্বনাম) - নামের বদলে
   I, you, he, she, it, we, they
   my, your, his, her, its, our, their

3. Verb (ক্রিয়া) - কাজ/অবস্থা
   Action: run, eat, write, play
   State: is, am, are, was, were
   
4. Adjective (বিশেষণ) - বিশেষ্যের গুণ
   Describes nouns: big house, red car, beautiful flower
   Example: The tall boy runs fast.

5. Adverb (ক্রিয়া বিশেষণ) - ক্রিয়ার গুণ
   Modifies verbs: quickly, slowly, carefully
   Example: She speaks softly.

6. Preposition (সম্বন্ধসূচক) - সম্পর্ক দেখায়
   in, on, at, under, over, between
   Example: The book is on the table.

7. Conjunction (সংযোজক) - জোড়া লাগায়
   and, but, or, because, although
   Example: I like tea and coffee.

8. Interjection (আবেগ) - অনুভূতি
   Wow! Oh! Alas! Hurray! Ouch!
   Example: Wow! That's amazing!

বাক্যে চিহ্নিতকরণ:
"The quick brown fox jumps over the lazy dog."
- The: Article (Adjective)
- quick, brown, lazy: Adjectives
- fox, dog: Nouns
- jumps: Verb
- over: Preposition

Practice:
Identify parts of speech:
"Rahim quickly runs to school every morning."
""",
            "metadata": {
                "subject": "English",
                "grade": "7-9",
                "topic": "Grammar",
                "difficulty": "beginner",
                "language": "en-bn",
            },
        },
        {
            "id": "english_literary_devices",
            "title": "Literary Devices - সাহিত্যিক কৌশল",
            "content": """
Literary Devices: লেখায় সৌন্দর্য ও প্রভাব বৃদ্ধির কৌশল

1. Simile (উপমা) - 'like' বা 'as' দিয়ে তুলনা
   • "He is as brave as a lion"
   • "Her smile is like sunshine"
   • Bangla: "তার মুখ চাঁদের মতো"

2. Metaphor (রূপক) - সরাসরি তুলনা
   • "Life is a journey"
   • "Time is money"
   • "The classroom was a zoo"

3. Personification (ব্যক্তিকরণ) - জড় বস্তুতে প্রাণ দেওয়া
   • "The wind whispered through the trees"
   • "The sun smiled down on us"
   • "Time flies"

4. Alliteration (অনুপ্রাস) - একই ধ্বনির পুনরাবৃত্তি
   • "Peter Piper picked a peck of pickled peppers"
   • "She sells seashells by the seashore"

5. Hyperbole (অতিশয়োক্তি) - বাড়িয়ে বলা
   • "I'm so hungry I could eat a horse"
   • "I've told you a million times"
   • "This bag weighs a ton"

6. Irony (বিদ্রূপ) - বিপরীত অর্থ
   Types:
   - Verbal: বলা এক, মানে অন্য
   - Situational: ঘটনা প্রত্যাশার বিপরীত
   - Dramatic: পাঠক জানে, চরিত্র জানে না

7. Onomatopoeia (শব্দানুকরণ) - শব্দ অনুকরণ
   • Buzz, hiss, bang, crash, meow, woof
   • Bangla: ঝম ঝম, টুং টাং

8. Symbolism (প্রতীকবাদ) - গভীর অর্থ
   • Dove = Peace
   • Red rose = Love
   • Cross = Christianity

বাস্তব প্রয়োগ:
"The stars danced in the night sky"
- Personification (stars can't dance)

"Time is a thief"
- Metaphor (comparing time to thief)

Literature তে ব্যবহার:
• কবিতায় সৌন্দর্য সৃষ্টি
• গল্পে emotion বৃদ্ধি
• বক্তব্য স্মরণীয় করা
• পাঠকের কল্পনা জাগানো
""",
            "metadata": {
                "subject": "English",
                "grade": "9-10",
                "topic": "Literary Analysis",
                "difficulty": "medium",
                "language": "en-bn",
            },
        },

        # ===== ICT =====
        {
            "id": "ict_python_basics",
            "title": "Python Programming Basics - পাইথন প্রোগ্রামিং মৌলিক",
            "content": """
Python: একটি সহজ ও জনপ্রিয় প্রোগ্রামিং ভাষা

1. Variables and Data Types (চলক ও ডাটা টাইপ)
   
   Integer (পূর্ণসংখ্যা):
   age = 15
   score = 100
   
   Float (দশমিক):
   price = 99.99
   pi = 3.14159
   
   String (টেক্সট):
   name = "Rahim"
   message = 'Hello World'
   
   Boolean (সত্য/মিথ্যা):
   is_student = True
   has_passed = False

2. Basic Operations (মৌলিক অপারেশন)
   
   Arithmetic:
   x = 10 + 5      # 15 (যোগ)
   y = 10 - 3      # 7 (বিয়োগ)
   z = 4 * 5       # 20 (গুণ)
   w = 20 / 4      # 5.0 (ভাগ)
   p = 2 ** 3      # 8 (ঘাত)
   
   String operations:
   greeting = "Hello" + " " + "World"  # "Hello World"
   repeat = "Hi " * 3                  # "Hi Hi Hi "

3. Input/Output (ইনপুট/আউটপুট)
   
   Output:
   print("Hello Bangladesh!")
   print("My age is", 15)
   
   Input:
   name = input("What is your name? ")
   age = int(input("Enter your age: "))

4. Conditional Statements (শর্ত)
   
   score = 85
   
   if score >= 80:
       print("A+ Grade")
   elif score >= 70:
       print("A Grade")
   else:
       print("Keep trying!")

5. Loops (পুনরাবৃত্তি)
   
   For loop:
   for i in range(5):
       print(i)     # Prints 0, 1, 2, 3, 4
   
   While loop:
   count = 0
   while count < 5:
       print(count)
       count += 1

6. Lists (তালিকা)
   
   fruits = ["apple", "banana", "mango"]
   print(fruits[0])        # "apple"
   fruits.append("orange") # Add item
   print(len(fruits))      # 4

7. Functions (ফাংশন)
   
   def greet(name):
       return f"Hello {name}!"
   
   message = greet("Rahim")
   print(message)  # "Hello Rahim!"

বাস্তব উদাহরণ:
```python
# Calculator Program
num1 = float(input("First number: "))
num2 = float(input("Second number: "))
operation = input("Operation (+, -, *, /): ")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    result = num1 / num2
else:
    result = "Invalid operation"

print(f"Result: {result}")
```

ব্যবহার:
• Web Development (Django, Flask)
• Data Science (Pandas, NumPy)
• Machine Learning (TensorFlow)
• Automation
• Game Development
""",
            "metadata": {
                "subject": "ICT",
                "grade": "9-10",
                "topic": "Programming",
                "difficulty": "beginner",
                "language": "en-bn",
            },
        },
        {
            "id": "ict_web_development",
            "title": "Web Development Fundamentals - ওয়েব ডেভেলপমেন্ট মৌলিক",
            "content": """
Web Development: ওয়েবসাইট তৈরির প্রযুক্তি

মূল তিনটি ভাষা:

1. HTML (HyperText Markup Language) - কাঠামো
   Purpose: ওয়েবপেজের structure তৈরি
   
   Basic Structure:
   ```html
   <!DOCTYPE html>
   <html>
   <head>
       <title>My First Page</title>
   </head>
   <body>
       <h1>Welcome!</h1>
       <p>This is a paragraph.</p>
       <a href="page2.html">Click here</a>
   </body>
   </html>
   ```
   
   Common Tags:
   • <h1> to <h6>: Headings
   • <p>: Paragraph
   • <a>: Link
   • <img>: Image
   • <div>: Container
   • <button>: Button

2. CSS (Cascading Style Sheets) - সাজসজ্জা
   Purpose: ওয়েবপেজের design ও রঙ
   
   Example:
   ```css
   body {
       background-color: lightblue;
       font-family: Arial;
   }
   
   h1 {
       color: navy;
       text-align: center;
   }
   
   button {
       background-color: green;
       color: white;
       padding: 10px;
   }
   ```
   
   Properties:
   • color: Text color
   • background-color: Background
   • font-size: Text size
   • margin/padding: Spacing
   • border: Border style

3. JavaScript - কার্যকারিতা
   Purpose: Interactive features যোগ করা
   
   Example:
   ```javascript
   // Button click event
   function greet() {
       alert("Hello from Bangladesh!");
   }
   
   // Form validation
   function validateForm() {
       let name = document.getElementById("name").value;
       if (name == "") {
           alert("Name is required!");
           return false;
       }
   }
   
   // Change content
   document.getElementById("demo").innerHTML = "New text!";
   ```

সম্পূর্ণ উদাহরণ:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Student Portal</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
        }
        .card {
            background: white;
            padding: 30px;
            border-radius: 10px;
            max-width: 400px;
            margin: 0 auto;
        }
        button {
            background-color: #4CAF50;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <div class="card">
        <h2>Student Login</h2>
        <input type="text" id="username" placeholder="Username">
        <input type="password" id="password" placeholder="Password">
        <button onclick="login()">Login</button>
    </div>
    
    <script>
        function login() {
            let username = document.getElementById("username").value;
            if (username) {
                alert("Welcome " + username + "!");
            } else {
                alert("Please enter username");
            }
        }
    </script>
</body>
</html>
```

Web Development এর পথ:
1. HTML শিখুন (কাঠামো)
2. CSS শিখুন (ডিজাইন)
3. JavaScript শিখুন (Interactivity)
4. Frameworks শিখুন (React, Vue)
5. Backend শিখুন (Node.js, Python)

Career Opportunities:
• Frontend Developer
• Backend Developer
• Full Stack Developer
• Web Designer
• UI/UX Developer
""",
            "metadata": {
                "subject": "ICT",
                "grade": "9-10",
                "topic": "Web Development",
                "difficulty": "medium",
                "language": "en-bn",
            },
        },

        # ===== BANGLA =====
        {
            "id": "bangla_grammar_basics",
            "title": "বাংলা ব্যাকরণ মৌলিক (Bangla Grammar Basics)",
            "content": """
বাংলা ব্যাকরণের মূল বিষয়সমূহ:

১. বর্ণ (Letters):
   স্বরবর্ণ (Vowels): অ আ ই ঈ উ ঊ ঋ এ ঐ ও ঔ (১১টি)
   ব্যঞ্জনবর্ণ (Consonants): ক খ গ ঘ ঙ... (৩৯টি)
   
   কার চিহ্ন:
   া (আ-কার), ি (ই-কার), ী (ঈ-কার), ু (উ-কার), ূ (ঊ-কার)
   ে (এ-কার), ৈ (ঐ-কার), ো (ও-কার), ৌ (ঔ-কার)

২. শব্দ (Words):
   প্রকার:
   • তৎসম: সংস্কৃত থেকে (চন্দ্র, সূর্য, মাতা)
   • তদ্ভব: সংস্কৃত থেকে পরিবর্তিত (চাঁদ, মা, হাত)
   • দেশি: বাংলার নিজস্ব (কুলা, ঢেঁকি)
   • বিদেশি: অন্য ভাষা থেকে (চেয়ার, টেবিল, স্কুল)

৩. পদ (Parts of Speech):
   • বিশেষ্য (Noun): নাম - রহিম, ঢাকা, বই
   • সর্বনাম (Pronoun): আমি, তুমি, সে, এটা
   • বিশেষণ (Adjective): লাল ফুল, ভালো ছেলে
   • ক্রিয়া (Verb): খাওয়া, যাওয়া, পড়া
   • অব্যয় (Indeclinable): এবং, কিন্তু, ও

৪. লিঙ্গ (Gender):
   • পুংলিঙ্গ (Masculine): বাবা, ভাই, রাজা
   • স্ত্রীলিঙ্গ (Feminine): মা, বোন, রানী
   • ক্লীবলিঙ্গ (Neuter): বই, টেবিল, গাছ

৫. বচন (Number):
   • একবচন (Singular): ছেলে, বই, গাছ
   • বহুবচন (Plural): ছেলেরা, বইগুলো, গাছগুলো
   
   বহুবচন করার উপায়:
   - রা/এরা: ছেলেরা, মেয়েরা
   - গুলো/গুলি: বইগুলো, ফুলগুলি
   - দের/দিগের: ছাত্রদের
   - বৃন্দ/গণ: শিক্ষকবৃন্দ, মন্ত্রীগণ

৬. কাল (Tense):
   • বর্তমান (Present): আমি খাই, সে পড়ে
   • অতীত (Past): আমি খেয়েছি, সে পড়েছিল
   • ভবিষ্যৎ (Future): আমি খাবো, সে পড়বে

৭. বাক্য (Sentence):
   প্রকার:
   • সরল বাক্য: একটি উদ্দেশ্য ও একটি বিধেয়
     "রহিম স্কুলে যায়"
   
   • জটিল বাক্য: একাধিক খণ্ডবাক্য
     "যে ছেলেটি দাঁড়িয়ে আছে, সে আমার ভাই"
   
   • যৌগিক বাক্য: দুটি স্বাধীন বাক্য
     "আমি বাজারে গেলাম এবং সবজি কিনলাম"

৮. কারক (Case):
   • কর্তৃকারক: যে কাজ করে (ছেলে পড়ে)
   • কর্মকারক: যাকে নিয়ে কাজ (বই পড়ে)
   • করণকারক: যা দিয়ে কাজ (কলম দিয়ে লেখে)
   • সম্প্রদানকারক: যার জন্য (গরিবকে দান)
   • অপাদানকারক: যা থেকে আলাদা (গাছ থেকে পড়ে)
   • অধিকরণকারক: যেখানে ঘটে (বাড়িতে আছি)

৯. সন্ধি (Sandhi):
   স্বরসন্ধি: বিদ্যা + আলয় = বিদ্যালয়
   ব্যঞ্জনসন্ধি: সৎ + জন = সজ্জন
   বিসর্গসন্ধি: নিঃ + চল = নিশ্চল

১০. সমাস (Compound):
    • দ্বন্দ্ব: মা-বাবা, ভাই-বোন
    • কর্মধারয়: নীলাম্বর = নীল যে অম্বর
    • তৎপুরুষ: রাজপুত্র = রাজার পুত্র
    • বহুব্রীহি: দশানন = দশ আনন যার (রাবণ)

অনুশীলন:
১. এই বাক্যে পদ চিহ্নিত করুন:
   "রহিম দ্রুত স্কুলে যায়"
   
২. বহুবচন করুন:
   ফুল → ফুলগুলো
   মানুষ → মানুষেরা
""",
            "metadata": {
                "subject": "Bangla",
                "grade": "8-10",
                "topic": "Grammar",
                "difficulty": "medium",
                "language": "bn",
            },
        },
    ]

    # Ingest documents
    ingested_count = 0
    failed_count = 0
    
    for doc in documents:
        try:
            await rag_engine.ingest_document(
                doc["id"],
                doc["title"],
                doc["content"],
                doc.get("metadata"),
            )
            print(f"✅ Ingested: {doc['title']}")
            ingested_count += 1
        except Exception as e:
            print(f"❌ Failed to ingest {doc['id']}: {e}")
            failed_count += 1

    print("\n" + "="*50)
    print("📚 NCTB CONTENT INGESTION COMPLETE!")
    print("="*50)
    print(f"\n📊 Summary:")
    print(f"  • Successfully ingested: {ingested_count} documents")
    print(f"  • Failed: {failed_count} documents")
    print(f"\n📖 Content Coverage:")
    print(f"  • Mathematics: Algebra, Geometry")
    print(f"  • Science: Biology, Physics")
    print(f"  • English: Grammar, Literature")
    print(f"  • ICT: Programming, Web Development")
    print(f"  • Bangla: Grammar")
    print(f"\n🌐 Languages: Bangla + English (bilingual)")
    print(f"📚 Grades: 7-10 (JSC, SSC)")
    print("="*50)


if __name__ == "__main__":
    try:
        asyncio.run(ingest_nctb_content())
    except Exception as e:
        print(f"\n❌ Error ingesting NCTB content: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
