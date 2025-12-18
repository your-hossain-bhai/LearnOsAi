"""LLM abstraction layer supporting multiple providers."""
import json
from typing import Optional

import httpx
from openai import AsyncOpenAI, OpenAI

from app.config import settings


class LLMClient:
    """Unified LLM client with support for multiple providers."""

    def __init__(self):
        """Initialize LLM client based on configured provider."""
        self.provider = settings.LLM_PROVIDER
        
        if self.provider == "openai":
            self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        elif self.provider == "google":
            try:
                import google.generativeai as genai
                genai.configure(api_key=settings.GOOGLE_API_KEY)
                self.client = genai
            except ImportError:
                raise ImportError("google-generativeai not installed")
        else:
            self.client = None

    async def generate_response(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        max_tokens: int = 1000,
        temperature: float = 0.7,
    ) -> str:
        """Generate a response from the LLM."""
        if self.provider == "openai":
            return await self._openai_generate(prompt, system_prompt, max_tokens, temperature)
        elif self.provider == "google":
            return await self._google_generate(prompt, system_prompt, max_tokens, temperature)
        elif self.provider == "local":
            return await self._local_generate(prompt, system_prompt, max_tokens, temperature)
        else:
            raise ValueError(f"Unknown LLM provider: {self.provider}")

    async def _openai_generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        max_tokens: int = 1000,
        temperature: float = 0.7,
    ) -> str:
        """Generate response using OpenAI."""
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        response = await self.client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
        )
        return response.choices[0].message.content or ""

    async def _google_generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        max_tokens: int = 1000,
        temperature: float = 0.7,
    ) -> str:
        """Generate response using Google Gemini."""
        try:
            full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
            model = self.client.GenerativeModel("gemini-pro")
            response = model.generate_content(full_prompt)
            return response.text or ""
        except Exception as e:
            raise RuntimeError(f"Google Gemini error: {e}")

    async def _local_generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        max_tokens: int = 1000,
        temperature: float = 0.7,
    ) -> str:
        """Generate response using local LLM endpoint."""
        # Stub for local model (e.g., Llama via local API)
        try:
            full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    "http://localhost:8000/generate",
                    json={
                        "prompt": full_prompt,
                        "max_tokens": max_tokens,
                        "temperature": temperature,
                    },
                    timeout=30.0,
                )
                data = response.json()
                return data.get("text", "")
        except Exception as e:
            raise RuntimeError(f"Local LLM error: {e}")

    async def get_embeddings(self, text: str) -> list[float]:
        """Get embeddings for text."""
        if self.provider == "openai":
            return await self._openai_embeddings(text)
        else:
            # Fallback to OpenAI for embeddings
            return await self._openai_embeddings(text)

    async def _openai_embeddings(self, text: str) -> list[float]:
        """Get embeddings using OpenAI."""
        try:
            sync_client = OpenAI(api_key=settings.OPENAI_API_KEY)
            response = sync_client.embeddings.create(
                model=settings.OPENAI_EMBEDDING_MODEL,
                input=text,
            )
            return response.data[0].embedding
        except Exception as e:
            raise RuntimeError(f"OpenAI embeddings error: {e}")

    async def generate_lesson_plan(
        self,
        grade_level: int,
        subject: str,
        topic: str,
        duration_min: int,
    ) -> dict:
        """Generate a lesson plan using LLM."""
        system_prompt = """You are an expert teacher and curriculum designer specializing in Bangladesh's NCTB curriculum.
Generate comprehensive, practical lesson plans that are age-appropriate and pedagogically sound.
Respond in JSON format with the following structure:
{
    "title": "lesson title",
    "objectives": ["objective 1", "objective 2"],
    "activities": [{"name": "activity", "duration_min": 10, "description": "details"}],
    "homework": ["homework task 1"],
    "resources": ["resource 1"],
    "bloom_levels_covered": ["remember", "understand", "apply"]
}"""

        prompt = f"""Create a lesson plan for:
Grade Level: {grade_level}
Subject: {subject}
Topic: {topic}
Duration: {duration_min} minutes
Language: English (but can reference Bangladesh context)

Ensure the plan includes multiple Bloom's taxonomy levels and is practical for teachers."""

        response = await self.generate_response(prompt, system_prompt, max_tokens=2000)
        
        # Try to parse as JSON
        try:
            # Find JSON in response
            start_idx = response.find("{")
            end_idx = response.rfind("}") + 1
            if start_idx >= 0 and end_idx > start_idx:
                json_str = response[start_idx:end_idx]
                return json.loads(json_str)
        except (json.JSONDecodeError, ValueError):
            pass

        # Fallback structure
        return {
            "title": topic,
            "objectives": ["Understand the topic", "Apply concepts"],
            "activities": [{"name": "Discussion", "duration_min": duration_min // 2}],
            "homework": ["Review notes"],
            "resources": ["Textbook"],
            "bloom_levels_covered": ["understand", "apply"],
        }

    async def generate_quiz(
        self,
        subject: str,
        topic: str,
        num_questions: int,
        bloom_levels: Optional[list[str]] = None,
        language: str = "en",
    ) -> list[dict]:
        """Generate quiz questions using LLM."""
        bloom_list = bloom_levels or ["understand", "apply", "analyze"]
        
        system_prompt = f"""You are an expert educator creating assessment questions for Bangladesh's NCTB curriculum.
Generate {num_questions} multiple-choice or short-answer questions.
Ensure diversity across Bloom's taxonomy levels: {', '.join(bloom_list)}
Language: {'Bangla' if language == 'bn' else 'English'}
Respond as a JSON array with this structure:
[{{
    "question": "question text",
    "options": ["option1", "option2", "option3", "option4"],
    "correct_answer": "correct option text",
    "explanation": "why this is correct",
    "bloom_level": "understand|apply|analyze|evaluate"
}}]"""

        prompt = f"""Create {num_questions} quiz questions on:
Subject: {subject}
Topic: {topic}
Bloom Levels: {', '.join(bloom_list)}"""

        response = await self.generate_response(prompt, system_prompt, max_tokens=3000)

        try:
            start_idx = response.find("[")
            end_idx = response.rfind("]") + 1
            if start_idx >= 0 and end_idx > start_idx:
                json_str = response[start_idx:end_idx]
                return json.loads(json_str)
        except (json.JSONDecodeError, ValueError):
            pass

        # Fallback
        return [
            {
                "question": f"Sample question about {topic}",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "correct_answer": "Option A",
                "explanation": "This is the correct answer.",
                "bloom_level": "understand",
            }
        ]


# Global LLM client instance
llm_client: Optional[LLMClient] = None


async def get_llm_client() -> LLMClient:
    """Get or create LLM client."""
    global llm_client
    if llm_client is None:
        llm_client = LLMClient()
    return llm_client
