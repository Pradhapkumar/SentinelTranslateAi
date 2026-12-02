/**
 * SentinelTranslate AI — RAG & Online LLM Help Chatbot Service Client
 */

export interface SourceDocument {
  chunk_id: string;
  filename: string;
  section: string;
  relevance_score: number;
  start_line: number;
  end_line: number;
  content_snippet: string;
}

export interface HelpChatResponse {
  status: string;
  query: string;
  answer: string;
  sources: SourceDocument[];
  confidence: number;
  domain: string;
  mode: string;
  follow_up_questions: string[];
}

export interface HelpTopic {
  category: string;
  title: string;
  description: string;
  sample_questions: string[];
}

export interface LLMProviderInfo {
  id: string;
  name: string;
  recommended: boolean;
  description: string;
}

const BASE_URL_CANDIDATES = [
  '/api/v1',
  'http://localhost:8000/api/v1',
  'http://localhost:8001/api/v1',
  'http://127.0.0.1:8000/api/v1',
  'http://127.0.0.1:8001/api/v1',
];

let workingBaseUrl: string | null = null;

async function fetchHelpEndpoint(endpoint: string, options: RequestInit): Promise<Response> {
  if (workingBaseUrl) {
    try {
      const res = await fetch(`${workingBaseUrl}${endpoint}`, options);
      if (res.ok) return res;
    } catch {
      workingBaseUrl = null;
    }
  }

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

  throw lastError || new Error('Unable to connect to SentinelTranslate AI Helpdesk service.');
}

export async function queryHelpChat(
  query: string,
  history?: Array<{ role: string; content: string }>,
  topK: number = 4,
  apiKey?: string,
  provider?: string,
  domainFocus?: string
): Promise<HelpChatResponse> {
  const response = await fetchHelpEndpoint('/help/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      query,
      history,
      top_k: topK,
      api_key: apiKey,
      provider: provider || 'gemini',
      domain_focus: domainFocus || 'auto',
    }),
  });

  return response.json();
}

export async function getHelpTopics(): Promise<HelpTopic[]> {
  const response = await fetchHelpEndpoint('/help/topics', { method: 'GET' });
  const data = await response.json();
  return data.topics || [];
}

export async function getHelpProviders(): Promise<LLMProviderInfo[]> {
  const response = await fetchHelpEndpoint('/help/providers', { method: 'GET' });
  const data = await response.json();
  return data.providers || [];
}

export async function reindexHelpDocs(): Promise<boolean> {
  const response = await fetchHelpEndpoint('/help/reindex', { method: 'POST' });
  const data = await response.json();
  return data.status === 'success';
}
