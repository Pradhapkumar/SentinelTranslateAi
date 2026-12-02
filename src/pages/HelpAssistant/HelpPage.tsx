import React, { useState, useEffect, useRef } from 'react';
import { 
  Bot, 
  Sparkles, 
  Send, 
  FileText, 
  ShieldCheck, 
  BookOpen, 
  RefreshCw, 
  Download, 
  Check, 
  Copy, 
  HelpCircle,
  Zap,
  ArrowRight,
  Settings,
  Key,
  Eye,
  EyeOff
} from 'lucide-react';
import { 
  queryHelpChat, 
  getHelpTopics, 
  reindexHelpDocs, 
  type HelpChatResponse, 
  type HelpTopic, 
  type SourceDocument 
} from '../../utils/helpService';

interface ChatItem {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  sources?: SourceDocument[];
  confidence?: number;
  domain?: string;
  mode?: string;
  followUpQuestions?: string[];
  timestamp: string;
}

const HelpPage: React.FC = () => {
  const [topics, setTopics] = useState<HelpTopic[]>([]);
  const [activeCategory, setActiveCategory] = useState<string>('all');
  const [inputQuery, setInputQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [reindexing, setReindexing] = useState(false);
  const [copiedId, setCopiedId] = useState<string | null>(null);

  // Settings State
  const [showSettings, setShowSettings] = useState(false);
  const [apiKey, setApiKey] = useState<string>(() => localStorage.getItem('sentinel_llm_api_key') || '');
  const [provider, setProvider] = useState<string>(() => localStorage.getItem('sentinel_llm_provider') || 'gemini');
  const [showApiKey, setShowApiKey] = useState(false);

  const [messages, setMessages] = useState<ChatItem[]>([
    {
      id: 'init-1',
      role: 'assistant',
      content: `### Welcome to SentinelTranslate AI — Intelligent Help & Domain Workspace

I am your **RAG & Domain AI Assistant**. I have indexed all project documentation, architecture specifications, API references, and **20 specialized domain categories**:

#### Domain Specializations:
- ⚔️ **Defense & Military Systems**: Nepali Army, Armed Police Force, Sinhala Defence Forces, security ranks, weapons classifications, and security operations.
- 🛕 **Traditional & Cultural Systems**: Festivals (Dashain, Vesak, Tihar, Chhath), Shilapatra stone inscriptions, religious rituals, ancient dynasties, and historical terms.
- ⚙️ **100% Offline System Architecture**: Translation pipeline (IndicTrans2, NLLB, PaddleOCR), custom vocabulary, and security protocols.

*You can configure an **Online LLM API Key (Google Gemini, OpenAI, Groq)** via the Settings button for enhanced real-time domain answers!*`,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    }
  ]);

  const chatEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    loadTopics();
  }, []);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const saveSettings = (newKey: string, newProvider: string) => {
    setApiKey(newKey);
    setProvider(newProvider);
    localStorage.setItem('sentinel_llm_api_key', newKey);
    localStorage.setItem('sentinel_llm_provider', newProvider);
  };

  const loadTopics = async () => {
    try {
      const fetchedTopics = await getHelpTopics();
      setTopics(fetchedTopics);
    } catch (e) {
      console.warn("Failed to load help topics:", e);
    }
  };

  const handleSendQuery = async (queryStr?: string) => {
    const textToSubmit = queryStr || inputQuery;
    if (!textToSubmit.trim() || loading) return;

    const userMsg: ChatItem = {
      id: `u_${Date.now()}`,
      role: 'user',
      content: textToSubmit.trim(),
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    };

    setMessages(prev => [...prev, userMsg]);
    if (!queryStr) setInputQuery('');
    setLoading(true);

    try {
      const history = messages.map(m => ({ role: m.role, content: m.content }));
      const response: HelpChatResponse = await queryHelpChat(
        textToSubmit,
        history,
        4,
        apiKey.trim() || undefined,
        provider,
        activeCategory === 'all' ? 'auto' : activeCategory
      );

      const botMsg: ChatItem = {
        id: `b_${Date.now()}`,
        role: 'assistant',
        content: response.answer,
        sources: response.sources,
        confidence: response.confidence,
        domain: response.domain,
        mode: response.mode,
        followUpQuestions: response.follow_up_questions,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      };

      setMessages(prev => [...prev, botMsg]);
    } catch (err) {
      setMessages(prev => [
        ...prev,
        {
          id: `e_${Date.now()}`,
          role: 'assistant',
          content: "⚠️ **RAG Connection Error**: Could not reach backend FastAPI server on `http://localhost:8000`. Please verify the backend service is running.",
          timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        }
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleReindex = async () => {
    setReindexing(true);
    try {
      const success = await reindexHelpDocs();
      if (success) {
        setMessages(prev => [
          ...prev,
          {
            id: `sys_${Date.now()}`,
            role: 'assistant',
            content: "✅ **Documentation & Domain Knowledge Reindexed**: Re-scanned project markdown docs and 20 specialized domain categories.",
            timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
          }
        ]);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setReindexing(false);
    }
  };

  const handleExportChat = () => {
    const chatContent = messages.map(m => `[${m.timestamp}] ${m.role.toUpperCase()}:\n${m.content}\n`).join('\n-------------------------\n');
    const blob = new Blob([chatContent], { type: 'text/markdown' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `Sentinel_Helpdesk_Transcript_${Date.now()}.md`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleCopyText = (id: string, text: string) => {
    navigator.clipboard.writeText(text);
    setCopiedId(id);
    setTimeout(() => setCopiedId(null), 2000);
  };

  const isOnlineActive = Boolean(apiKey.trim());

  return (
    <div className="max-w-7xl mx-auto space-y-6">
      {/* Header Banner */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-blue-950/40 to-slate-900 border border-slate-800 shadow-xl">
        <div className="flex items-center space-x-4">
          <div className="p-3.5 rounded-2xl bg-blue-500/10 border border-blue-500/30 text-blue-400">
            <Sparkles className="w-8 h-8" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h1 className="text-2xl font-bold text-slate-100">AI Helpdesk & Domain Assistant</h1>
              {isOnlineActive ? (
                <span className="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-blue-500/20 text-blue-300 border border-blue-500/30 flex items-center gap-1">
                  <Zap className="w-3.5 h-3.5 text-amber-400" /> Online ({provider.toUpperCase()})
                </span>
              ) : (
                <span className="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 flex items-center gap-1">
                  <ShieldCheck className="w-3.5 h-3.5" /> 100% Offline RAG
                </span>
              )}
            </div>
            <p className="text-sm text-slate-400 mt-1">
              Ask natural language questions about Defense & Military, Traditional & Cultural terms, Nepali/Sinhala translation, or REST APIs.
            </p>
          </div>
        </div>

        <div className="flex items-center space-x-3">
          <button
            onClick={() => setShowSettings(!showSettings)}
            className={`px-4 py-2 rounded-xl text-xs font-medium transition-colors flex items-center gap-2 border ${
              showSettings
                ? 'bg-blue-600 text-white border-blue-500'
                : 'bg-slate-800 hover:bg-slate-700 text-slate-200 border-slate-700'
            }`}
          >
            <Settings className="w-4 h-4" />
            <span>LLM Settings</span>
          </button>

          <button
            onClick={handleReindex}
            disabled={reindexing}
            className="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 text-xs font-medium transition-colors flex items-center gap-2"
          >
            <RefreshCw className={`w-4 h-4 ${reindexing ? 'animate-spin text-blue-400' : ''}`} />
            {reindexing ? 'Reindexing...' : 'Reindex Docs'}
          </button>

          <button
            onClick={handleExportChat}
            className="px-4 py-2 rounded-xl bg-blue-600 hover:bg-blue-500 text-white text-xs font-medium transition-colors flex items-center gap-2 shadow-lg shadow-blue-600/20"
          >
            <Download className="w-4 h-4" /> Export Chat
          </button>
        </div>
      </div>

      {/* Settings Drawer */}
      {showSettings && (
        <div className="p-6 rounded-2xl bg-slate-900 border border-slate-800 space-y-4 shadow-xl">
          <div className="flex items-center justify-between border-b border-slate-800 pb-3">
            <h3 className="text-sm font-semibold text-slate-100 flex items-center gap-2">
              <Key className="w-4 h-4 text-blue-400" /> Online LLM API Key Settings
            </h3>
            <button
              onClick={() => setShowSettings(false)}
              className="text-xs text-slate-400 hover:text-slate-200"
            >
              Close
            </button>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="space-y-2">
              <label className="text-xs font-medium text-slate-300">Select LLM Provider</label>
              <div className="grid grid-cols-3 gap-2">
                {[
                  { id: 'gemini', label: 'Google Gemini' },
                  { id: 'openai', label: 'OpenAI' },
                  { id: 'groq', label: 'Groq AI' },
                ].map((item) => (
                  <button
                    key={item.id}
                    onClick={() => saveSettings(apiKey, item.id)}
                    className={`py-2 px-3 rounded-xl text-xs font-medium transition-all border ${
                      provider === item.id
                        ? 'bg-blue-600/30 text-blue-300 border-blue-500'
                        : 'bg-slate-800 text-slate-400 border-slate-700 hover:text-slate-200'
                    }`}
                  >
                    {item.label}
                  </button>
                ))}
              </div>
            </div>

            <div className="space-y-2">
              <label className="text-xs font-medium text-slate-300 flex items-center justify-between">
                <span>API Key ({provider.toUpperCase()})</span>
                {apiKey && <span className="text-emerald-400 text-xs">✓ Active & Saved</span>}
              </label>
              <div className="relative">
                <input
                  type={showApiKey ? 'text' : 'password'}
                  value={apiKey}
                  onChange={(e) => saveSettings(e.target.value, provider)}
                  placeholder={`Paste your ${provider.toUpperCase()} API Key...`}
                  className="w-full bg-slate-950 text-slate-100 placeholder-slate-600 text-xs rounded-xl pl-3.5 pr-10 py-2.5 border border-slate-700 outline-none focus:border-blue-500"
                />
                <button
                  type="button"
                  onClick={() => setShowApiKey(!showApiKey)}
                  className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-200"
                >
                  {showApiKey ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Main Grid Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        {/* Left Sidebar: Knowledge Topics */}
        <div className="lg:col-span-1 space-y-4">
          <div className="p-4 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-3">
            <h3 className="text-xs font-semibold text-slate-400 uppercase tracking-wider flex items-center gap-1.5">
              <BookOpen className="w-4 h-4 text-blue-400" /> Topics & FAQ Starters
            </h3>

            <div className="space-y-1">
              <button
                onClick={() => setActiveCategory('all')}
                className={`w-full text-left px-3 py-2 rounded-xl text-xs font-medium transition-colors ${
                  activeCategory === 'all'
                    ? 'bg-blue-600/20 text-blue-400 border border-blue-500/30'
                    : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800'
                }`}
              >
                All Topics & Domains
              </button>

              {topics.map((t) => (
                <button
                  key={t.category}
                  onClick={() => setActiveCategory(t.category)}
                  className={`w-full text-left px-3 py-2 rounded-xl text-xs font-medium transition-colors ${
                    activeCategory === t.category
                      ? 'bg-blue-600/20 text-blue-400 border border-blue-500/30'
                      : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800'
                  }`}
                >
                  {t.title}
                </button>
              ))}
            </div>
          </div>

          {/* Quick Questions Card */}
          <div className="p-4 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-3">
            <h4 className="text-xs font-semibold text-slate-300 flex items-center gap-1.5">
              <HelpCircle className="w-4 h-4 text-emerald-400" /> Quick Starter Prompts
            </h4>
            <div className="space-y-2">
              {topics
                .filter(t => activeCategory === 'all' || t.category === activeCategory)
                .flatMap(t => t.sample_questions)
                .slice(0, 6)
                .map((q, idx) => (
                  <button
                    key={idx}
                    onClick={() => handleSendQuery(q)}
                    className="w-full text-left p-2.5 rounded-xl bg-slate-800/60 hover:bg-slate-800 text-slate-300 hover:text-blue-300 text-xs border border-slate-700/50 transition-colors flex items-center justify-between group"
                  >
                    <span className="line-clamp-2">{q}</span>
                    <ArrowRight className="w-3.5 h-3.5 opacity-0 group-hover:opacity-100 text-blue-400 transition-opacity flex-shrink-0 ml-1" />
                  </button>
                ))}
            </div>
          </div>
        </div>

        {/* Right Main Chat Window */}
        <div className="lg:col-span-3 flex flex-col h-[680px] rounded-2xl bg-slate-900/90 border border-slate-800 overflow-hidden shadow-xl">
          {/* Chat Messages Log */}
          <div className="flex-1 overflow-y-auto p-6 space-y-5">
            {messages.map((msg) => (
              <div
                key={msg.id}
                className={`flex flex-col ${msg.role === 'user' ? 'items-end' : 'items-start'}`}
              >
                <div
                  className={`max-w-[85%] rounded-2xl p-5 border ${
                    msg.role === 'user'
                      ? 'bg-blue-600 text-white border-blue-500/40 rounded-br-none shadow-lg shadow-blue-600/20'
                      : 'bg-slate-800/90 text-slate-200 border-slate-700/80 rounded-bl-none shadow-lg'
                  }`}
                >
                  {/* Bot Header Bar */}
                  {msg.role === 'assistant' && (
                    <div className="flex items-center justify-between mb-3 pb-2 border-b border-slate-700/60 text-xs text-slate-400">
                      <div className="flex items-center gap-2">
                        <span className="p-1 rounded-lg bg-blue-500/20 text-blue-400 border border-blue-500/30">
                          <Bot className="w-4 h-4" />
                        </span>
                        <span className="font-semibold text-slate-200">
                          Sentinel AI Assistant {msg.mode?.includes('online') ? '⚡ Online LLM' : '🛡️ Offline RAG'}
                        </span>
                      </div>

                      <div className="flex items-center space-x-3">
                        {msg.confidence && (
                          <span className="px-2 py-0.5 rounded text-[11px] font-medium bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                            {(msg.confidence * 100).toFixed(0)}% Document Match
                          </span>
                        )}
                        <button
                          onClick={() => handleCopyText(msg.id, msg.content)}
                          className="p-1 text-slate-400 hover:text-slate-200 transition-colors"
                          title="Copy response"
                        >
                          {copiedId === msg.id ? <Check className="w-4 h-4 text-emerald-400" /> : <Copy className="w-4 h-4" />}
                        </button>
                      </div>
                    </div>
                  )}

                  {/* Formatted Markdown Content */}
                  <div className="prose prose-invert max-w-none text-xs sm:text-sm leading-relaxed whitespace-pre-wrap">
                    {msg.content}
                  </div>

                  {/* Sources Section */}
                  {msg.sources && msg.sources.length > 0 && (
                    <div className="mt-4 pt-3 border-t border-slate-700/60">
                      <div className="text-xs font-semibold text-blue-300 flex items-center gap-1.5 mb-2">
                        <FileText className="w-4 h-4" /> Indexed Document Sources & RAG References:
                      </div>
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                        {msg.sources.map((src, i) => (
                          <div
                            key={i}
                            className="p-2.5 rounded-xl bg-slate-950/70 border border-slate-800 text-xs space-y-1"
                          >
                            <div className="flex items-center justify-between text-blue-400 font-medium">
                              <span className="truncate">📄 {src.filename}</span>
                              <span className="text-[10px] text-slate-400">L{src.start_line}-{src.end_line}</span>
                            </div>
                            <p className="text-[11px] text-slate-400 font-medium truncate">{src.section}</p>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}

                  {/* Suggested Follow ups */}
                  {msg.followUpQuestions && msg.followUpQuestions.length > 0 && (
                    <div className="mt-4 pt-3 border-t border-slate-700/60">
                      <span className="text-xs text-slate-400 font-medium mb-2 block">Follow-up prompts:</span>
                      <div className="flex flex-wrap gap-2">
                        {msg.followUpQuestions.map((q, i) => (
                          <button
                            key={i}
                            onClick={() => handleSendQuery(q)}
                            className="px-3 py-1.5 rounded-xl bg-slate-900/80 hover:bg-blue-600/30 text-slate-300 hover:text-blue-300 text-xs border border-slate-700/60 transition-colors flex items-center gap-1.5"
                          >
                            <Zap className="w-3 h-3 text-blue-400" />
                            <span>{q}</span>
                          </button>
                        ))}
                      </div>
                    </div>
                  )}
                </div>

                <span className="text-[10px] text-slate-500 mt-1 px-1">{msg.timestamp}</span>
              </div>
            ))}

            {loading && (
              <div className="flex items-center space-x-3 p-4 rounded-2xl bg-slate-800/80 border border-slate-700 text-slate-300 w-fit">
                <Sparkles className="w-5 h-5 text-blue-400 animate-spin" />
                <span className="text-xs text-slate-300">
                  {isOnlineActive ? `Invoking ${provider.toUpperCase()} Online LLM with domain RAG context...` : 'Searching local RAG vector index...'}
                </span>
              </div>
            )}

            <div ref={chatEndRef} />
          </div>

          {/* Input Box */}
          <div className="p-4 bg-slate-950 border-t border-slate-800 flex items-center space-x-3">
            <input
              type="text"
              value={inputQuery}
              onChange={(e) => setInputQuery(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSendQuery()}
              placeholder="Ask about Defense (ranks/operations), Traditional (Dashain/Vesak/stone inscriptions), APIs..."
              className="flex-1 bg-slate-900 text-slate-100 placeholder-slate-500 text-xs sm:text-sm rounded-xl px-4 py-3 outline-none border border-slate-700/80 focus:border-blue-500 transition-colors shadow-inner"
            />
            <button
              onClick={() => handleSendQuery()}
              disabled={!inputQuery.trim() || loading}
              className="px-5 py-3 rounded-xl bg-blue-600 hover:bg-blue-500 disabled:opacity-40 disabled:hover:bg-blue-600 text-white font-medium text-xs sm:text-sm transition-colors flex items-center gap-2 shadow-lg shadow-blue-600/20"
            >
              <span>Send</span>
              <Send className="w-4 h-4" />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default HelpPage;
