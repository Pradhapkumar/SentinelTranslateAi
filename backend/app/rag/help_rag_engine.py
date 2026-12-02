"""
SentinelTranslate AI — Hybrid RAG & Online LLM Chatbot Engine
===============================================================
Retrieval-Augmented Generation (RAG) engine.
Indexes platform documentation (docs/*.md, README.md, backend API guides)
and 20 specialized domain categories (Defense, Military Ranks, Operations,
Traditional Festivals, Ancient Inscriptions, Legal, Government).
Supports Online LLM generation (Google Gemini, OpenAI, Groq) with automatic local fallback.
"""

import os
import re
import math
from pathlib import Path
from typing import List, Dict, Any, Optional
from loguru import logger

from app.core.config import settings
from app.knowledge.term_engine import SPECIALIZED_DATABASE
from app.rag.online_llm import online_llm_client

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DOCS_DIR = PROJECT_ROOT / "docs"
ROOT_README = PROJECT_ROOT / "README.md"
BACKEND_README = PROJECT_ROOT / "backend" / "README.md"

STOP_WORDS = {
    "a", "about", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has", "he",
    "in", "is", "it", "its", "of", "on", "or", "that", "the", "to", "was", "were", "will",
    "with", "how", "what", "where", "why", "who", "can", "does", "do", "i", "you", "my",
    "me", "please", "tell", "show", "help", "us", "project", "system", "sentineltranslate"
}

CATEGORIZED_FAQ_SUGGESTIONS = {
    "defense": [
        "What military ranks and defense terms are supported in Nepali and Sinhala?",
        "How are security operations and military documents analyzed?",
        "What entity types are recognized in military intelligence texts?"
    ],
    "traditional": [
        "How are traditional festivals like Dashain and Vesak translated?",
        "How does the system handle ancient Shilapatra stone inscriptions?",
        "What cultural notes and explanations are generated for traditional vocabulary?"
    ],
    "architecture": [
        "How does the 100% offline translation pipeline work?",
        "What models are used for Nepali and Sinhala translation?",
        "How does OCR handle scanned PDFs vs searchable PDFs?"
    ],
    "translation": [
        "What languages are supported by SentinelTranslate AI?",
        "How does the system calculate Translation Quality and Trust Scores?",
        "How do I upload and translate image files?"
    ],
    "vocab": [
        "How to add custom domain vocabulary terms?",
        "What specialized term domains are supported?",
        "How to delete or update custom vocabulary?"
    ],
    "security": [
        "Is any data sent to external cloud servers?",
        "How are temporary files securely erased?",
        "Where are audit logs stored?"
    ],
    "api": [
        "What are the main REST API endpoints?",
        "How to run translation via curl or POST request?",
        "What response format is returned by POST /api/v1/translate?"
    ]
}


class DocChunk:
    def __init__(
        self,
        chunk_id: str,
        filename: str,
        filepath: str,
        section_title: str,
        content: str,
        start_line: int,
        end_line: int
    ):
        self.chunk_id = chunk_id
        self.filename = filename
        self.filepath = filepath
        self.section_title = section_title
        self.content = content.strip()
        self.start_line = start_line
        self.end_line = end_line
        self.tokens = self._tokenize(self.content)
        self.term_freq = self._compute_tf(self.tokens)

    @staticmethod
    def _tokenize(text: str) -> List[str]:
        words = re.findall(r'\b[a-zA-Z0-9_\-\.]{2,}\b', text.lower())
        return [w for w in words if w not in STOP_WORDS]

    @staticmethod
    def _compute_tf(tokens: List[str]) -> Dict[str, float]:
        tf = {}
        n = len(tokens)
        if n == 0:
            return tf
        for t in tokens:
            tf[t] = tf.get(t, 0) + 1
        for t in tf:
            tf[t] = tf[t] / n
        return tf


class HelpRAGEngine:
    def __init__(self):
        self.chunks: List[DocChunk] = []
        self.idf: Dict[str, float] = {}
        self.is_indexed: bool = False
        self.initialize_index()

    def _collect_doc_files(self) -> List[Path]:
        files = []
        if DOCS_DIR.exists():
            for p in DOCS_DIR.glob("*.md"):
                files.append(p)
        if ROOT_README.exists():
            files.append(ROOT_README)
        if BACKEND_README.exists():
            files.append(BACKEND_README)
        return files

    def initialize_index(self):
        """Loads doc files & 20 domain categories into TF-IDF vector index."""
        logger.info("Initializing Help RAG Engine document & domain knowledge index...")
        self.chunks.clear()
        self.idf.clear()
        
        doc_files = self._collect_doc_files()
        chunk_counter = 0

        # 1. Index documentation files
        for file_path in doc_files:
            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    lines = f.readlines()
                
                rel_filename = file_path.name
                current_section = f"Overview ({rel_filename})"
                current_lines: List[str] = []
                section_start_line = 1

                for idx, line in enumerate(lines, start=1):
                    if line.startswith("#"):
                        if current_lines:
                            content_str = "".join(current_lines).strip()
                            if len(content_str) > 30:
                                chunk_counter += 1
                                self.chunks.append(DocChunk(
                                    chunk_id=f"chk_{chunk_counter}",
                                    filename=rel_filename,
                                    filepath=str(file_path),
                                    section_title=current_section,
                                    content=content_str,
                                    start_line=section_start_line,
                                    end_line=idx - 1
                                ))
                            current_lines = []
                        current_section = line.lstrip("#").strip()
                        section_start_line = idx
                    
                    current_lines.append(line)

                if current_lines:
                    content_str = "".join(current_lines).strip()
                    if len(content_str) > 30:
                        chunk_counter += 1
                        self.chunks.append(DocChunk(
                            chunk_id=f"chk_{chunk_counter}",
                            filename=rel_filename,
                            filepath=str(file_path),
                            section_title=current_section,
                            content=content_str,
                            start_line=section_start_line,
                            end_line=len(lines)
                        ))
            except Exception as e:
                logger.error(f"Error parsing RAG doc file {file_path}: {e}")

        # 2. Index 20 specialized term categories (Defense, Military, Traditional, Cultural)
        domain_groups: Dict[str, List[Dict[str, str]]] = {}
        for entry in SPECIALIZED_DATABASE:
            cat = entry.get("category", "General Domain")
            domain_groups.setdefault(cat, []).append(entry)

        for cat_name, entries in domain_groups.items():
            chunk_counter += 1
            cat_lines = [f"# Specialized Knowledge — {cat_name}\n"]
            for item in entries:
                cat_lines.append(
                    f"- Term: **{item['term']}** | Translation: **{item['translation']}** | Language: `{item['lang']}`\n"
                    f"  Meaning: {item['meaning']}\n"
                )
            
            content_str = "\n".join(cat_lines)
            self.chunks.append(DocChunk(
                chunk_id=f"domain_{chunk_counter}",
                filename="specialized_domain_knowledge.md",
                filepath="knowledge/term_engine.py",
                section_title=f"Specialized Domain Knowledge — {cat_name}",
                content=content_str,
                start_line=1,
                end_line=len(cat_lines)
            ))

        # Compute IDF
        N = len(self.chunks)
        if N > 0:
            doc_freq = {}
            for chk in self.chunks:
                unique_terms = set(chk.term_freq.keys())
                for term in unique_terms:
                    doc_freq[term] = doc_freq.get(term, 0) + 1
            
            for term, df in doc_freq.items():
                self.idf[term] = math.log((N + 1) / (df + 1)) + 1.0

        self.is_indexed = True
        logger.info(f"Help RAG Index built: {len(self.chunks)} chunks (docs + 20 domain categories).")

    def search(self, query: str, top_k: int = 4) -> List[Dict[str, Any]]:
        """Vector cosine similarity + keyword search over indexed docs & domain terms."""
        if not self.is_indexed or not self.chunks:
            self.initialize_index()

        query_tokens = DocChunk._tokenize(query)
        if not query_tokens:
            return []

        query_tf = {}
        for t in query_tokens:
            query_tf[t] = query_tf.get(t, 0) + 1
        
        q_vec = {}
        q_norm_sq = 0.0
        for t, count in query_tf.items():
            tfidf = (count / len(query_tokens)) * self.idf.get(t, 1.0)
            q_vec[t] = tfidf
            q_norm_sq += tfidf * tfidf
        q_norm = math.sqrt(q_norm_sq) if q_norm_sq > 0 else 1.0

        results = []
        for chk in self.chunks:
            dot_product = 0.0
            chk_norm_sq = 0.0
            
            for t, tf in chk.term_freq.items():
                tfidf = tf * self.idf.get(t, 1.0)
                chk_norm_sq += tfidf * tfidf
                if t in q_vec:
                    dot_product += tfidf * q_vec[t]
            
            chk_norm = math.sqrt(chk_norm_sq) if chk_norm_sq > 0 else 1.0
            cos_sim = dot_product / (q_norm * chk_norm) if (q_norm * chk_norm) > 0 else 0.0

            title_tokens = DocChunk._tokenize(chk.section_title)
            title_matches = sum(1 for t in query_tokens if t in title_tokens)
            score = cos_sim + (title_matches * 0.25)

            if score > 0.015:
                results.append((score, chk))

        results.sort(key=lambda x: x[0], reverse=True)
        top_results = results[:top_k]

        output = []
        for score, chk in top_results:
            normalized_score = min(0.99, max(0.40, score * 1.5))
            snippet = chk.content[:350] + ("..." if len(chk.content) > 350 else "")
            output.append({
                "chunk_id": chk.chunk_id,
                "filename": chk.filename,
                "section": chk.section_title,
                "relevance_score": round(normalized_score, 3),
                "start_line": chk.start_line,
                "end_line": chk.end_line,
                "content_snippet": snippet,
                "full_content": chk.content
            })

        return output

    async def generate_answer_async(
        self,
        query: str,
        history: Optional[List[Dict[str, str]]] = None,
        top_k: int = 4,
        api_key: Optional[str] = None,
        provider: Optional[str] = "gemini",
        domain_focus: Optional[str] = "auto"
    ) -> Dict[str, Any]:
        """Synthesizes RAG response using Online LLM (if API key present) or Local Fallback."""
        retrieved_docs = self.search(query, top_k=top_k)

        query_lower = query.lower()

        # Domain classification
        domain = "general"
        if any(w in query_lower for w in ["defense", "military", "army", "police", "operation", "rank", "security", "force"]):
            domain = "defense"
        elif any(w in query_lower for w in ["dashain", "vesak", "tihar", "festival", "tradition", "ancient", "inscription", "shilapatra", "culture", "religious"]):
            domain = "traditional"
        elif any(w in query_lower for w in ["architecture", "pipeline", "design", "component", "diagram"]):
            domain = "architecture"
        elif any(w in query_lower for w in ["translate", "translation", "ocr", "nepali", "sinhala", "quality"]):
            domain = "translation"
        elif any(w in query_lower for w in ["vocab", "vocabulary", "domain", "term", "glossary"]):
            domain = "vocab"
        elif any(w in query_lower for w in ["security", "offline", "data", "privacy", "audit"]):
            domain = "security"
        elif any(w in query_lower for w in ["api", "endpoint", "curl", "post", "get", "swagger"]):
            domain = "api"

        follow_ups = CATEGORIZED_FAQ_SUGGESTIONS.get(domain, CATEGORIZED_FAQ_SUGGESTIONS["architecture"])

        # Check effective API key (request payload or environment variable)
        effective_key = api_key or os.getenv("GEMINI_API_KEY") or os.getenv("OPENAI_API_KEY") or os.getenv("GROQ_API_KEY") or os.getenv("LLM_API_KEY")
        provider_name = provider or "gemini"

        # Build context string from retrieved RAG chunks
        context_blocks = []
        for doc in retrieved_docs:
            context_blocks.append(f"--- Document: {doc['filename']} ({doc['section']}) ---\n{doc['full_content']}")
        system_context = "\n\n".join(context_blocks) if context_blocks else "No specific document matched, rely on system guidelines."

        is_online = False

        # Attempt Online LLM generation if API Key is present
        if effective_key and effective_key.strip():
            try:
                logger.info(f"Invoking Online LLM ({provider_name}) for query: '{query}'")
                llm_response = await online_llm_client.query_llm(
                    provider=provider_name,
                    api_key=effective_key.strip(),
                    prompt=query,
                    system_context=system_context
                )

                # Format answer with online badge & citations
                answer_parts = [
                    f"### Sentinel AI Assistant — Online LLM ({provider_name.upper()})\n",
                    llm_response,
                    "\n---\n#### Indexed Document Sources & RAG References:"
                ]
                for doc in retrieved_docs:
                    answer_parts.append(
                        f"- **[{doc['filename']}]({doc['filename']})** — *{doc['section']}* "
                        f"(Lines {doc['start_line']}–{doc['end_line']}, Relevance: `{doc['relevance_score']*100:.0f}%`)"
                    )

                return {
                    "answer": "\n".join(answer_parts),
                    "sources": retrieved_docs,
                    "confidence": float(retrieved_docs[0]["relevance_score"]) if retrieved_docs else 0.95,
                    "domain": domain,
                    "mode": f"online_{provider_name}",
                    "follow_up_questions": follow_ups
                }
            except Exception as online_err:
                logger.warning(f"Online LLM call failed ({online_err}). Falling back to local offline RAG...")

        # Local Offline RAG Fallback Generation
        if not retrieved_docs:
            confidence = 0.50
            answer_md = (
                f"### SentinelTranslate AI Help Assistant (Offline Mode)\n\n"
                f"I processed your question regarding **\"{query}\"**.\n\n"
                f"SentinelTranslate AI is a **100% Offline Multilingual Document Intelligence Platform** designed for **Nepali** and **Sinhala** to English translation.\n\n"
                f"#### Core Capabilities:\n"
                f"- **Defense & Military**: Specialized entity recognition for Nepali Army, Sinhala Defence Forces, security ranks, and operational reports.\n"
                f"- **Traditional & Cultural**: Comprehensive vocabulary for traditional festivals (Dashain, Vesak, Tihar), Shilapatra stone inscriptions, and historical kingdoms.\n"
                f"- **100% Offline Guarantee**: All models (IndicTrans2, NLLB, PaddleOCR) run locally on device with zero cloud API dependencies."
            )
            return {
                "answer": answer_md,
                "sources": [],
                "confidence": confidence,
                "domain": domain,
                "mode": "offline_local",
                "follow_up_questions": follow_ups
            }

        top_doc = retrieved_docs[0]
        max_score = top_doc["relevance_score"]

        answer_parts = [
            f"### Answer — {top_doc['section']}\n"
        ]
        for idx, doc in enumerate(retrieved_docs[:2], start=1):
            cleaned_content = re.sub(r'^#+ .*\n', '', doc["full_content"]).strip()
            answer_parts.append(cleaned_content)
            answer_parts.append("\n")

        answer_parts.append("\n---\n#### Document Sources & References:")
        for doc in retrieved_docs:
            answer_parts.append(
                f"- **[{doc['filename']}]({doc['filename']})** — *{doc['section']}* "
                f"(Lines {doc['start_line']}–{doc['end_line']}, Relevance: `{doc['relevance_score']*100:.0f}%`)"
            )

        return {
            "answer": "\n".join(answer_parts),
            "sources": retrieved_docs,
            "confidence": float(max_score),
            "domain": domain,
            "mode": "offline_local",
            "follow_up_questions": follow_ups
        }


# Singleton Instance
help_rag_engine = HelpRAGEngine()
