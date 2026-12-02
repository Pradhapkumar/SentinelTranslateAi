/**
 * SentinelTranslate AI API Client
 * Fail-safe client with automatic port detection (8000 / 8001 / Vite proxy).
 */

export interface FullPipelineResponse {
  status: string;
  job_id: string;
  ocr_used: boolean;
  ocr_text: string;
  ocr_confidence?: number;
  ocr_needs_review?: boolean;
  source_language: string;
  source_language_code: string;
  language_confidence: number;
  translated_text: string;
  translation_model: string;
  translation_quality: number;
  translation_memory_hit: boolean;
  vocabulary_terms: string[];
  cultural_notes: Array<{ term: string; explanation: string; domain?: string }>;
  specialized_terms: Record<string, string[]>;
  term_explanations: Array<{ original: string; translation: string; category: string; meaning: string }>;
  pages_processed: number;
  words_processed: number;
  message?: string;
  entities: Array<{ id: number; text: string; entity_type: string; label: string; confidence: number }>;
  trust_score: number;
  ocr_quality_score?: number;
  summary?: { summary: string };
  risk_analysis?: { risk_level: string; score: number };
  entity_graph?: { nodes: any[]; edges: any[] };
  insights: string[];
  xai_explanations?: Record<string, any>;
  ocr_time_ms?: number;
  lang_detect_time_ms: number;
  translation_time_ms: number;
  total_time_ms: number;
}

export interface OCRSandboxResponse {
  job_id: string;
  pages: Array<{
    page_number: number;
    text: string;
    words: Array<{ text: string; confidence: number; bbox: number[] }>;
    paragraphs: string[];
    confidence: number;
    word_count: number;
  }>;
  full_text: string;
  avg_confidence: number;
  needs_review: boolean;
  editable: boolean;
  processing_time_ms: number;
}

// Target endpoints to try in order (Vite proxy, Direct Port 8001, Direct Port 8000)
const BASE_URL_CANDIDATES = [
  '/api/v1',
  'http://localhost:8001/api/v1',
  'http://localhost:8000/api/v1',
  'http://127.0.0.1:8001/api/v1',
  'http://127.0.0.1:8000/api/v1',
];

let workingBaseUrl: string | null = null;

async function fetchWithFallback(endpoint: string, options: RequestInit): Promise<Response> {
  // If we already found a working base URL, try it first
  if (workingBaseUrl) {
    try {
      const res = await fetch(`${workingBaseUrl}${endpoint}`, options);
      if (res.ok) return res;
    } catch {
      workingBaseUrl = null; // Reset on failure
    }
  }

  // Iterate over candidate base URLs
  let lastError: any = null;
  for (const baseUrl of BASE_URL_CANDIDATES) {
    try {
      const res = await fetch(`${baseUrl}${endpoint}`, options);
      if (res.ok) {
        workingBaseUrl = baseUrl;
        return res;
      }
    } catch (err) {
      lastError = err;
    }
  }

  throw lastError || new Error('Unable to connect to SentinelTranslate AI backend server.');
}

export async function translateText(text: string, sourceLang: string = 'auto'): Promise<FullPipelineResponse> {
  const response = await fetchWithFallback('/translate/text', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      text,
      source_lang: sourceLang,
    }),
  });

  return response.json();
}

export async function uploadDocument(file: File): Promise<{ job_id: string; filename: string }> {
  const formData = new FormData();
  formData.append('file', file);

  const response = await fetchWithFallback('/upload', {
    method: 'POST',
    body: formData,
  });

  return response.json();
}

export async function translateJob(jobId: string, domain?: string): Promise<FullPipelineResponse> {
  const response = await fetchWithFallback('/translate', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      job_id: jobId,
      domain,
    }),
  });

  return response.json();
}

export async function runOCR(jobId: string): Promise<OCRSandboxResponse> {
  const response = await fetchWithFallback('/ocr', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      job_id: jobId,
    }),
  });

  return response.json();
}
