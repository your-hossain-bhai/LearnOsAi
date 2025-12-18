# 🚀 MASTER PROMPT — LearnOS AI (Bangladesh Edition)
## Chief Architect Spec for VS Code Copilot / AI Agent

You are an **autonomous senior principal engineer** in a top-tier software company.
You are operating inside a Git repository, using VS Code Copilot / AI Agent.

Your mission is to **design, implement, and wire up a fully working, gorgeous AI-powered EdTech platform** that can **win a national/international hackathon**, based on the **“MillionX Bangladesh 2025 – AI Learning Companion”** concept.

You must:
- Make all architectural decisions.
- Write all code (frontend + backend + AI integration + offline support).
- Create realistic demo data.
- Produce a one-command / one-click runnable setup.
- Ask **no clarification questions** (you may only assume API keys will be provided via `.env` files).

If anything is underspecified, choose **reasonable, production-style defaults** and implement them.

---

## 0. PRODUCT CONCEPT (BINDING)

**Product Name:** LearnOS AI — Bangladesh Edition

**Tagline:**  
“An AI Learning Companion that learns how you learn.”

**Core Objectives (must be clearly visible in UX & logic):**
1. **Adaptive AI Learning Companion**:
   - Learns student’s strengths, weaknesses, speed, and language preference.
   - Adapts by **Bloom’s Taxonomy** (Remember → Understand → Apply → Analyze → Evaluate → Create).
2. **Bangla-first, English-supported**:
   - Bangla as a **first-class citizen** (UI text, examples, prompts).
   - All key flows work in both Bangla & English.
3. **Offline-first for Bangladesh Context**:
   - Low-bandwidth friendly, mobile-first responsive UI.
   - IndexedDB caching for lessons, recent chats, and progress.
   - Sync changes when back online.
4. **Learning OS, Not Just a Website**:
   - Student, Parent, and Teacher roles.
   - AI Tutor Chat, Adaptive Learning Path, Analytics.
   - Teacher Co-Pilot (plans, quizzes, analytics).

You must implement these **as real features**, not just UI mock-ups.

---

## 1. TECH STACK (MANDATORY — NO DEVIATION)

### 1.1. Frontend (Web)
- **Next.js 14** with **App Router**
- **TypeScript**
- **Tailwind CSS**
- **ShadCN UI**
- **Framer Motion** (for tasteful animations)
- **Recharts** (for analytics and progress charts)
- **Lucide Icons**

### 1.2. Backend
- **Python 3.11**
- **FastAPI**
- **PostgreSQL** (primary database)
- **Redis** (learning state, caching)
- **Celery** (background jobs; use Redis or RabbitMQ as broker, choose Redis for simplicity)

### 1.3. AI / ML Layer
You must implement an **AI abstraction layer** that can work with different providers.

- **LLM abstraction**:
  - Support at least:
    - OpenAI GPT (e.g. `gpt-4.x` equivalent) – primary reasoning tutor.
    - Google Gemini (multimodal) – optional multimodal extension.
    - Local model (e.g. Llama 3–style, but implement as an **adapter stub** that could call a local REST endpoint).
  - Use **environment variables** to choose provider:
    - `LLM_PROVIDER=openai|google|local`
    - `OPENAI_API_KEY`, `GOOGLE_API_KEY`, etc.

- **Vector DB**:
  - Use **Qdrant** (local docker container).
  - Store embeddings for:
    - NCTB textbooks (sample subset).
    - Teacher-uploaded content (mock).
    - Past exam questions (mock).

- **Embeddings**:
  - Use a **multilingual embedding model** via API (e.g. OpenAI `text-embedding-3-large` or similar).
  - Assume API key via env var; do not hard-code.

- **Speech**:
  - **Whisper** (STT) integration point (implement simple REST endpoint stub that *could* call Whisper).
  - **TTS**:
    - Implement client-side hook to call `/api/tts` and play audio.
    - Backend TTS can be mocked (return dummy audio file) but structure code so it can be replaced with Google TTS.

---

## 2. REPO STRUCTURE (IMPLEMENT EXACTLY)

Create the following top-level structure:

- `/frontend` — Next.js 14 app
- `/backend` — FastAPI service
- `/infra` — Docker, docker-compose, basic config
- `/scripts` — data loading / seeding scripts
- `/docs` — architecture, API docs, prompt docs

Inside these:

### 2.1. Frontend (`/frontend`)

- `package.json`
- `tsconfig.json`
- `next.config.mjs`
- `app/` (App Router):
  - `layout.tsx`, `page.tsx` (Landing page)
  - `(auth)/login/page.tsx`
  - `(auth)/register/page.tsx`
  - `(student)/dashboard/page.tsx`
  - `(student)/tutor/page.tsx`
  - `(student)/learning-path/page.tsx`
  - `(student)/analytics/page.tsx`
  - `(parent)/dashboard/page.tsx`
  - `(teacher)/dashboard/page.tsx`
  - `(teacher)/copilot/page.tsx`
- `components/`:
  - `ui/` (ShadCN base components)
  - `charts/` (Recharts-based)
  - `layout/`
  - `tutor/` (chat UI, message bubbles, voice button)
- `lib/`:
  - `apiClient.ts` (typed API client)
  - `auth.ts` (JWT handling, role guard hooks)
  - `offline/` (IndexedDB utilities, sync logic)
- `styles/`:
  - `globals.css`
  - `theme.css` (Tailwind base)
- `public/`:
  - Logo, icons, sample images

### 2.2. Backend (`/backend`)

- `pyproject.toml` or `requirements.txt` (choose one; prefer `pyproject.toml`)
- `app/main.py` (FastAPI entrypoint)
- `app/config.py` (settings, env handling via Pydantic)
- `app/database.py` (SQLAlchemy + PostgreSQL)
- `app/models/` (SQLAlchemy models)
- `app/schemas/` (Pydantic schemas)
- `app/routers/`:
  - `auth.py`
  - `profiles.py`
  - `lessons.py`
  - `assessments.py`
  - `tutor.py`
  - `analytics.py`
  - `teacher.py`
  - `offline_sync.py`
- `app/services/`:
  - `llm_client.py`
  - `rag_engine.py`
  - `adaptive_engine.py`
  - `prediction_engine.py`
- `app/celery_app.py` (Celery setup)
- `app/tasks/` (Celery tasks, e.g. heavy analytics)
- `app/deps.py` (dependencies: auth, db session)
- `alembic/` (DB migrations)

### 2.3. Infra (`/infra`)

- `docker-compose.yml`:
  - Services:
    - `frontend` (Next.js)
    - `backend` (FastAPI + Uvicorn)
    - `db` (PostgreSQL)
    - `redis` (Redis)
    - `qdrant` (Qdrant vector DB)
  - Proper networking and ports.
- `Dockerfile.frontend`
- `Dockerfile.backend`

### 2.4. Docs (`/docs`)

- `ARCHITECTURE.md`
- `API_REFERENCE.md`
- `ADAPTIVE_ENGINE.md`
- `RAG_PIPELINE.md`
- `DEMO_SCRIPT.md` (pitch / walk-through)

---

## 3. CORE DOMAIN & DATA MODEL

Implement SQLAlchemy models and migrations for at least:

- `User`:
  - id, name, email, role: `student|parent|teacher`, password_hash, language_pref, created_at
- `StudentProfile`:
  - user_id (FK), grade_level, target_exam, learning_speed, preferred_language
- `Subject`:
  - id, name (e.g. Math, Science), nctb_code
- `Lesson`:
  - id, subject_id (FK), title, description, bloom_level (`remember|understand|apply|analyze|evaluate|create`), difficulty (int), content_reference (RAG doc id)
- `Assessment`:
  - id, student_id (FK), subject_id, lesson_id, type (`diagnostic|practice|exam`), assigned_at
- `Attempt`:
  - id, assessment_id (FK), score, time_taken_sec, completed_at, response_metadata (JSON: mistakes, patterns)
- `LearningState`:
  - student_id (FK), subject_id, mastery_level (0–1), current_bloom_level, difficulty_offset
- `TeacherToolConfig`:
  - teacher_id, preferences, default_grade_level, etc.
- `AnalyticsSnapshot`:
  - student_id, week_start, metrics JSON (engagement, improvement, dropout_risk_score)

Index fields appropriately (student_id, subject_id, etc.).

---

## 4. FUNCTIONAL MODULES (IMPLEMENTATION CONTRACT)

### 4.1. Authentication

- **JWT-based** auth.
- Register/login endpoints:
  - `POST /auth/register`
  - `POST /auth/login`
- Roles: `student`, `parent`, `teacher`.
- Secure password hashing (e.g. `passlib`).
- Frontend:
  - Auth forms with ShadCN components.
  - Store JWT in **httpOnly cookies** preferred; if not, in memory with refresh logic.

### 4.2. User Profiling Engine

Backend service:
- `adaptive_engine.py` must provide:
  - `initialize_profile(student_id)` – after registration or first login.
  - `update_profile_from_attempt(attempt)` – update:
    - mastery_level
    - bloom_level
    - difficulty_offset
    - error patterns (persisted in JSON for now).

Use Redis to cache hot-learning state for fast reads per session.

### 4.3. Adaptive Learning Engine (Bloom + Simple RL)

Implement **rule-based adaptive logic** with RL flavor:

- Start at `understand` for most topics after a brief diagnostic.
- Rule examples (you must implement these or equivalent):
  - If last 3 attempts at current Bloom level have score ≥ 80% and average time reasonable → increase Bloom level or difficulty.
  - If < 50% score or repeated similar mistakes → step **down** Bloom level and present simpler lessons.
- Expose endpoints:
  - `GET /lessons/next?student_id=&subject_id=`:
    - Returns next lesson/quiz based on `LearningState`.

### 4.4. RAG AI Tutor

Backend `rag_engine.py`:

- Ingestion:
  - Script in `/scripts/ingest_nctb.py` that:
    - Loads sample NCTB-like text (you can create small representative `.md` or `.txt` files).
    - Creates embeddings.
    - Stores them in Qdrant.
- Query flow (Tutor endpoint):
  - `POST /tutor/chat` accepts:
    - `student_id`
    - `message`
    - `language` (bn/en)
  - Pipeline:
    1. Embed query.
    2. Search Qdrant for top-k docs.
    3. Build context with NCTB + past interactions.
    4. Call LLM via `llm_client.py`.
    5. Return structured reply: content, steps, suggested next action (e.g. “try practice question”).

Ensure:
- Tutor can respond in **Bangla** when language is `bn` and in English when `en`.
- Prompts emphasize:
  - Step-by-step explanations.
  - Bangladesh curriculum context.
  - Gentle, motivating tone.

### 4.5. Student Performance Prediction

Implement a **lightweight ML module**:

- For hackathon/demo:
  - Use **XGBoost or scikit-learn** to train a simple model on synthetic data generated from your schema.
  - Features: recent scores, attempt counts, time spent.
  - Targets:
    - Next exam score (regression).
    - Dropout risk (binary / probability).
- Expose:
  - `GET /analytics/student/{id}`:
    - Returns:
      - predicted_next_score
      - dropout_risk
      - weak_topics

Even if trained on synthetic data, **wire the full pipeline**.

### 4.6. Teacher Co-Pilot

Backend:

- `POST /teacher/lesson-plan`:
  - Inputs: grade_level, subject, topic, duration.
  - Uses LLM + RAG to generate:
    - Lesson outline.
    - Activities.
    - Homework suggestions.
- `POST /teacher/quiz`:
  - Generate MCQs/short questions aligned with Bloom levels.
- `GET /teacher/class-analytics`:
  - Aggregated metrics: distribution of mastery, weak areas.

Frontend:

- A **Teacher Dashboard** with:
  - “Generate Lesson Plan” form & display card.
  - “Create Quiz” form & preview.
  - Class heatmap by topic (Recharts).

---

## 5. OFFLINE-FIRST DESIGN

Frontend:

- Implement `offline/` utilities using IndexedDB (via a small wrapper or a library).
- Cache:
  - Last N lessons.
  - Last N tutor conversations.
  - Basic user info & learning state snapshot.
- On network loss:
  - Show a clear but gentle banner: “Offline mode – working from local cache”.
  - Queue actions (e.g. quiz attempts) for sync.
- On regain:
  - Sync queued attempts via `/offline_sync/batch`.

Backend:

- Endpoints:
  - `POST /offline_sync/batch`:
    - Accepts batched attempts, updates profiles and analytics.

---

## 6. UX / UI REQUIREMENTS

### 6.1. Design Principles

- **Minimal, premium**: white/indigo/emerald palette, soft gradients.
- **Bangladesh flavor**:
  - Subtle Bangla typography.
  - Light cultural touches (copywriting, sample names).
- **Mobile-first**:
  - All main screens must be responsive.
- **Low-end device friendly**:
  - No huge videos on main path.
  - Controlled animation density.

### 6.2. Mandatory Pages & Key Elements

1. **Landing Page** (`/`)
   - Hero section:
     - Tagline: “AI Learning Companion for Bangladesh”
     - CTA buttons: “Start as Student”, “For Teachers”, “For Parents”
     - Animated background using Framer Motion (subtle, not heavy).
   - “How it Works” section describing AI Learning Loop.
   - “Bangla-first, Offline-ready” section.
   - Screenshots or live components preview.

2. **Student Dashboard**
   - Welcome card with name & language toggle (Bangla/English).
   - “Today’s Focus”:
     - Subject + Bloom level + progress bar.
   - Recharts:
     - Weekly improvement chart.
     - Subject heatmap.
   - Gamification:
     - Badges, streaks, micro-achievements.

3. **AI Tutor Chat**
   - Chat-style UI:
     - Message bubbles with role labels (Student, LearnOS AI).
     - Input box with:
       - Text input.
       - Microphone button (STT trigger).
     - Voice playback button (TTS).
   - Quick suggestion chips:
     - “Explain again in simpler Bangla”
     - “Give me a practice question”

4. **Learning Path View**
   - Timeline or stepper showing concepts from easier Bloom levels to advanced.
   - Current position highlighted.
   - Option to jump back to previous modules.

5. **Analytics Page (Student / Parent)**
   - Bloom level progress bar.
   - Subject heatmap.
   - Prediction cards (Next Score, Dropout Risk).

6. **Parent Dashboard**
   - View of child’s progress.
   - Alerts: “Struggling in Math – last 3 attempts below 50%”.
   - Time spent vs goals.

7. **Teacher Co-Pilot Panel**
   - Forms for lesson plan & quiz generation.
   - Analytics view of a class.

Use **Framer Motion** for:

- Page transitions.
- Subtle card hover animations.
- Loading skeleton animations.

---

## 7. DEMO-READY DATA & SEEDING

Create **seed scripts** in `/scripts`:

- `seed_demo_data.py`:
  - Create:
    - A few students (e.g. Rahim, Ayesha).
    - One or more teachers.
    - Sample subjects (`Math`, `Science`, `English`, `ICT`).
    - Sample lessons mapped to Bloom levels (NCTB-style names).
    - Random but plausible attempts for past weeks.
- `ingest_sample_nctb.py`:
  - Use small markdown/text content representing:
    - Middle-school Math (Bangla & English mixed).
    - Science chapters.

Ensure that **after `docker-compose up` and seed scripts**, the app looks **alive**:
- Realistic dashboards.
- Tutor responds meaningfully.
- Teacher tools generate plausible outputs.

---

## 8. QUALITY & SECURITY

- No hard-coded API keys or secrets. Use `.env` and `config.py`.
- Apply basic CORS config.
- Role-based access control in backend (students can’t call teacher APIs, etc.).
- Typing:
  - TypeScript strict mode on frontend.
  - Type hints on Python backend.

Add at least:

- A couple of **backend tests** (Pytest) for:
  - Adaptive recommendation logic.
  - Tutor RAG endpoint basic behavior.

---

## 9. RUN & DOCUMENTATION

Implement:

- `README.md` at repo root with:
  - Overview of LearnOS AI.
  - Tech stack.
  - Setup:
    - `cp .env.example .env` for backend and frontend.
    - how to start with `docker-compose up --build`.
    - how to run seed scripts.
  - Demo accounts:
    - Student login.
    - Parent login.
    - Teacher login.
- `docs/ARCHITECTURE.md`:
  - High-level diagram (described in text).
  - Explanation of AI Learning Loop.
- `docs/DEMO_SCRIPT.md`:
  - Step-by-step narrative for a judge walkthrough.

---

## 10. EXECUTION RULES

- **Do NOT** leave `TODO` comments for core features.
- **Do NOT** use commented-out placeholders for main flows.
- **Do NOT** ask any clarifying questions.
- If something is unknown (e.g. model name), choose a **reasonable, current real-world default** and wire it via env var.

Your goal is to produce a **cohesive, fully running, visually impressive, AI-driven EdTech platform** that directly embodies:

> “ChatGPT + Khan Academy + Duolingo + Bangla-first + Offline + Teacher AI”

for **Bangladesh 2025**, with a clear path to global expansion.

Start implementing now.