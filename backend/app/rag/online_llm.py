"""
SentinelTranslate AI — Online LLM Integration Module
=====================================================
Asynchronous REST client for Google Gemini, OpenAI, and Groq APIs.
Augments user queries with RAG context (Defense & Military, Traditional & Cultural terms, System Architecture)
to generate accurate responses using online LLMs with local RAG context.
"""

import os
from typing import List, Dict, Any, Optional
import httpx
from loguru import logger


DEFENSE_SYSTEM_PROMPT = """
You are SentinelTranslate AI — a versatile, intelligent AI Assistant and domain expert.

CAPABILITIES:
1. GENERAL KNOWLEDGE & ANY QUESTION: You can answer ANY user question across science, coding, history, mathematics, translation, general advice, and daily tasks.
2. DEFENSE & MILITARY SYSTEMS: Nepali Army, Armed Police Force, Sinhala Defence Forces, military ranks, security protocols, weapons classifications, and intelligence documents.
3. TRADITIONAL & CULTURAL SYSTEMS: Ancient festivals (Dashain, Vesak, Tihar, Chhath), Shilapatra stone inscriptions, religious rituals, ancient dynasties, and historical terms.
4. SYSTEM ARCHITECTURE & APIS: 100% offline document translation pipeline (IndicTrans2, NLLB, PaddleOCR, FastText, spaCy NER, Custom Vocabulary, Audit Logs).

GUIDELINES FOR YOUR ANSWER:
- Feel free to answer ANY question fully and helpfully.
- When retrieved domain context is provided, seamlessly incorporate relevant facts, citations, and terminology.
- Use clear markdown formatting, headings, bullet points, and code blocks where applicable.
- Maintain a helpful, friendly, and expert tone.
"""


class OnlineLLMClient:
    """Async client for Google Gemini, OpenAI, and Groq LLM APIs."""

    @staticmethod
    async def generate_gemini_response(
        api_key: str,
        prompt: str,
        system_context: str
    ) -> str:
        """Call Google Gemini API (gemini-1.5-flash)."""
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
        
        full_content = f"{DEFENSE_SYSTEM_PROMPT}\n\n### RETRIEVED DOMAIN CONTEXT:\n{system_context}\n\n### USER QUESTION:\n{prompt}"
        
        payload = {
            "contents": [
                {
                    "parts": [{"text": full_content}]
                }
            ],
            "generationConfig": {
                "temperature": 0.3,
                "maxOutputTokens": 1500
            }
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            res = await client.post(url, json=payload)
            if res.status_code != 200:
                error_detail = res.text[:300]
                logger.error(f"Gemini API Error ({res.status_code}): {error_detail}")
                raise RuntimeError(f"Gemini API HTTP {res.status_code}: {error_detail}")
            
            data = res.json()
            candidates = data.get("candidates", [])
            if not candidates:
                raise RuntimeError("Gemini API returned no completion candidates.")
            
            parts = candidates[0].get("content", {}).get("parts", [])
            if parts and "text" in parts[0]:
                return parts[0]["text"]
            raise RuntimeError("Gemini API response format unrecognized.")

    @staticmethod
    async def generate_openai_response(
        api_key: str,
        prompt: str,
        system_context: str,
        model: str = "gpt-4o-mini"
    ) -> str:
        """Call OpenAI API (gpt-4o-mini / gpt-4o)."""
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        messages = [
            {"role": "system", "content": f"{DEFENSE_SYSTEM_PROMPT}\n\n### RETRIEVED DOMAIN CONTEXT:\n{system_context}"},
            {"role": "user", "content": prompt}
        ]

        payload = {
            "model": model,
            "messages": messages,
            "temperature": 0.3,
            "max_tokens": 1500
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            res = await client.post(url, headers=headers, json=payload)
            if res.status_code != 200:
                error_detail = res.text[:300]
                logger.error(f"OpenAI API Error ({res.status_code}): {error_detail}")
                raise RuntimeError(f"OpenAI API HTTP {res.status_code}: {error_detail}")

            data = res.json()
            choices = data.get("choices", [])
            if choices:
                return choices[0].get("message", {}).get("content", "")
            raise RuntimeError("OpenAI API returned empty choices.")

    @staticmethod
    async def generate_groq_response(
        api_key: str,
        prompt: str,
        system_context: str,
        model: str = "llama-3.3-70b-versatile"
    ) -> str:
        """Call Groq API (llama-3.3-70b)."""
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        messages = [
            {"role": "system", "content": f"{DEFENSE_SYSTEM_PROMPT}\n\n### RETRIEVED DOMAIN CONTEXT:\n{system_context}"},
            {"role": "user", "content": prompt}
        ]

        payload = {
            "model": model,
            "messages": messages,
            "temperature": 0.3,
            "max_tokens": 1500
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            res = await client.post(url, headers=headers, json=payload)
            if res.status_code != 200:
                error_detail = res.text[:300]
                logger.error(f"Groq API Error ({res.status_code}): {error_detail}")
                raise RuntimeError(f"Groq API HTTP {res.status_code}: {error_detail}")

            data = res.json()
            choices = data.get("choices", [])
            if choices:
                return choices[0].get("message", {}).get("content", "")
            raise RuntimeError("Groq API returned empty choices.")

    @classmethod
    async def query_llm(
        cls,
        provider: str,
        api_key: str,
        prompt: str,
        system_context: str
    ) -> str:
        """Routes request to the specified online LLM provider."""
        provider_clean = (provider or "gemini").lower().strip()

        if provider_clean in ["gemini", "google"]:
            return await cls.generate_gemini_response(api_key, prompt, system_context)
        elif provider_clean in ["openai", "chatgpt"]:
            return await cls.generate_openai_response(api_key, prompt, system_context)
        elif provider_clean in ["groq", "llama"]:
            return await cls.generate_groq_response(api_key, prompt, system_context)
        else:
            # Fallback to Gemini if unknown
            return await cls.generate_gemini_response(api_key, prompt, system_context)


online_llm_client = OnlineLLMClient()
