"""
SentinelTranslate AI — Help & RAG Chatbot Router
=================================================
FastAPI API endpoints for project assistance, RAG search, and Online LLMs (Gemini/OpenAI/Groq).
"""

from typing import List, Dict, Any, Optional
from fastapi import APIRouter, HTTPException, Query, status
from pydantic import BaseModel, Field
from loguru import logger

from app.rag.help_rag_engine import help_rag_engine, CATEGORIZED_FAQ_SUGGESTIONS

router = APIRouter(prefix="/help", tags=["Help AI Chatbot"])


# ── Schemas ────────────────────────────────────────────────────────────────
class ChatMessage(BaseModel):
    role: str = Field(..., description="Role: 'user' or 'assistant'")
    content: str = Field(..., description="Message text")


class ChatQueryRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=1000, description="User question about the project or domain")
    history: Optional[List[ChatMessage]] = Field(default=None, description="Previous conversation history")
    top_k: int = Field(default=4, ge=1, le=10, description="Number of document chunks to retrieve")
    api_key: Optional[str] = Field(default=None, description="Optional Online LLM API key (Gemini, OpenAI, Groq)")
    provider: Optional[str] = Field(default="gemini", description="LLM provider: 'gemini', 'openai', 'groq'")
    domain_focus: Optional[str] = Field(default="auto", description="Domain focus: 'defense', 'traditional', 'system', 'auto'")


class SourceDocument(BaseModel):
    chunk_id: str
    filename: str
    section: str
    relevance_score: float
    start_line: int
    end_line: int
    content_snippet: str


class ChatQueryResponse(BaseModel):
    status: str = "success"
    query: str
    answer: str
    sources: List[SourceDocument]
    confidence: float
    domain: str
    mode: str = "offline_local"
    follow_up_questions: List[str]


class HelpTopic(BaseModel):
    category: str
    title: str
    description: str
    sample_questions: List[str]


# ── Endpoints ──────────────────────────────────────────────────────────────
@router.post("/chat", response_model=ChatQueryResponse, summary="Query RAG Project & Domain Chatbot")
async def chat_with_help_bot(payload: ChatQueryRequest):
    """
    Submits a natural language query to the SentinelTranslate AI Chatbot.
    Uses RAG retrieval over project docs and 20 specialized term domains (Defense, Traditional, Legal).
    Invokes Online LLM (Gemini, OpenAI, Groq) if an API key is provided, or falls back to local RAG.
    """
    try:
        query_text = payload.query.strip()
        history_list = [h.model_dump() for h in payload.history] if payload.history else None
        
        result = await help_rag_engine.generate_answer_async(
            query=query_text,
            history=history_list,
            top_k=payload.top_k,
            api_key=payload.api_key,
            provider=payload.provider,
            domain_focus=payload.domain_focus
        )

        sources_formatted = [SourceDocument(**s) for s in result["sources"]]

        return ChatQueryResponse(
            query=query_text,
            answer=result["answer"],
            sources=sources_formatted,
            confidence=result["confidence"],
            domain=result["domain"],
            mode=result.get("mode", "offline_local"),
            follow_up_questions=result["follow_up_questions"]
        )
    except Exception as e:
        logger.error(f"Error in help chatbot API: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Help Chatbot processing error: {str(e)}"
        )


@router.get("/topics", summary="Get Categorized Help & Domain Topics")
async def get_help_topics():
    """Returns curated help desk categories and sample starter questions."""
    topics = [
        HelpTopic(
            category="defense",
            title="Defense & Military Systems",
            description="Nepali Army, Armed Police Force, Sinhala Defence Forces, security ranks, and operational terminology.",
            sample_questions=CATEGORIZED_FAQ_SUGGESTIONS["defense"]
        ),
        HelpTopic(
            category="traditional",
            title="Traditional & Cultural Systems",
            description="Dashain, Vesak, Tihar, Shilapatra stone inscriptions, ancient dynasties, and historical terms.",
            sample_questions=CATEGORIZED_FAQ_SUGGESTIONS["traditional"]
        ),
        HelpTopic(
            category="architecture",
            title="System Architecture & Pipeline",
            description="Overview of 100% offline translation, OCR, chunking, and model orchestration.",
            sample_questions=CATEGORIZED_FAQ_SUGGESTIONS["architecture"]
        ),
        HelpTopic(
            category="translation",
            title="Translation & OCR Engines",
            description="Nepali and Sinhala models (IndicTrans2, NLLB, PaddleOCR) and quality scoring.",
            sample_questions=CATEGORIZED_FAQ_SUGGESTIONS["translation"]
        ),
        HelpTopic(
            category="vocab",
            title="Custom Domain Vocabulary",
            description="Managing specialized military, legal, government, and technical dictionaries.",
            sample_questions=CATEGORIZED_FAQ_SUGGESTIONS["vocab"]
        ),
        HelpTopic(
            category="security",
            title="Security, Privacy & Audit",
            description="On-device privacy guarantees, secure temp file erasure, and audit logging.",
            sample_questions=CATEGORIZED_FAQ_SUGGESTIONS["security"]
        ),
        HelpTopic(
            category="api",
            title="REST API Integration",
            description="Endpoints for document upload, pipeline execution, export, and system health.",
            sample_questions=CATEGORIZED_FAQ_SUGGESTIONS["api"]
        )
    ]
    return {"status": "success", "topics": topics}


@router.get("/providers", summary="Get Available LLM Providers")
async def get_llm_providers():
    """Returns supported Online LLM backends and status."""
    return {
        "status": "success",
        "providers": [
            {
                "id": "gemini",
                "name": "Google Gemini (gemini-1.5-flash)",
                "recommended": True,
                "description": "Fast, high quality response generation via Google AI API key."
            },
            {
                "id": "openai",
                "name": "OpenAI (gpt-4o-mini / gpt-4o)",
                "recommended": False,
                "description": "Standard OpenAI chat completion API key."
            },
            {
                "id": "groq",
                "name": "Groq (llama-3.3-70b)",
                "recommended": False,
                "description": "Ultra-fast open weights inference via Groq API key."
            },
            {
                "id": "offline",
                "name": "Offline Local RAG Engine",
                "recommended": False,
                "description": "100% local on-device RAG synthesis without internet connection."
            }
        ]
    }


@router.post("/reindex", summary="Reindex RAG Documentation & Domain Terms")
async def reindex_docs():
    """Forces the RAG engine to re-scan docs and 20 specialized term domains."""
    try:
        help_rag_engine.initialize_index()
        return {
            "status": "success",
            "message": "Documentation and domain knowledge successfully reindexed.",
            "total_chunks": len(help_rag_engine.chunks)
        }
    except Exception as e:
        logger.error(f"Reindexing failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Reindexing error: {str(e)}"
        )
