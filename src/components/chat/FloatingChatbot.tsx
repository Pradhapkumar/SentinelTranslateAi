import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Bot, 
  X, 
  Send, 
  Sparkles, 
  RefreshCw, 
  FileText, 
  ChevronRight, 
  Copy, 
  Check, 
  HelpCircle,
  ShieldCheck,
  Cpu,
  Settings,
  Key,
  Zap,
  Eye,
  EyeOff
} from 'lucide-react';
import { queryHelpChat, type HelpChatResponse, type SourceDocument } from '../../utils/helpService';

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  sources?: SourceDocument[];
  confidence?: number;
  mode?: string;
  followUpQuestions?: string[];
  timestamp: string;
}

const DEFAULT_STARTER_PROMPTS = [
  "What military ranks and defense terms are supported?",
  "How are traditional festivals like Dashain and Vesak handled?",
  "How does 100% offline document translation work?",
  "What REST API endpoints are available?",
];

const FloatingChatbot: React.FC = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [showSettings, setShowSettings] = useState(false);
  const [inputQuery, setInputQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [copiedId, setCopiedId] = useState<string | null>(null);

  // Settings State
  const [apiKey, setApiKey] = useState<string>(() => localStorage.getItem('sentinel_llm_api_key') || '');
  const [provider, setProvider] = useState<string>(() => localStorage.getItem('sentinel_llm_provider') || 'gemini');
  const [showApiKey, setShowApiKey] = useState(false);

  const [messages, setMessages] = useState<Message[]>([
    {
      id: 'welcome-1',
      role: 'assistant',
      content: "Hello! I am **Sentinel AI Helpdesk & Domain Assistant**. I am specialized in:\n- ⚔️ **Defense & Military Systems** (Nepali Army, Sinhala Defence Forces, security ranks, military operations)\n- 🛕 **Traditional & Cultural Systems** (Dashain, Vesak, Shilapatra stone inscriptions)\n- ⚙️ **100% Offline System Architecture & APIs**\n\n*Tip: Click the gear icon to add an Online LLM API key (Google Gemini, OpenAI, Groq) for enhanced real-time intelligence!*",
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    }
  ]);

  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    if (isOpen) {
      scrollToBottom();
    }
  }, [messages, isOpen]);

  const saveSettings = (newKey: string, newProvider: string) => {
    setApiKey(newKey);
    setProvider(newProvider);
    localStorage.setItem('sentinel_llm_api_key', newKey);
    localStorage.setItem('sentinel_llm_provider', newProvider);
  };

  const handleSend = async (queryText?: string) => {
    const textToSubmit = queryText || inputQuery;
    if (!textToSubmit.trim() || loading) return;

    const userMsg: Message = {
      id: `usr_${Date.now()}`,
      role: 'user',
      content: textToSubmit.trim(),
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    };

    setMessages(prev => [...prev, userMsg]);
    if (!queryText) setInputQuery('');
    setLoading(true);

    try {
      const historyPayload = messages.map(m => ({
        role: m.role,
        content: m.content,
      }));

      const res: HelpChatResponse = await queryHelpChat(
        textToSubmit,
        historyPayload,
        4,
        apiKey.trim() || undefined,
        provider,
        'auto'
      );

      const botMsg: Message = {
        id: `bot_${Date.now()}`,
        role: 'assistant',
        content: res.answer,
        sources: res.sources,
        confidence: res.confidence,
        mode: res.mode,
        followUpQuestions: res.follow_up_questions,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      };

      setMessages(prev => [...prev, botMsg]);
    } catch (err: any) {
      const errorMsg: Message = {
        id: `err_${Date.now()}`,
        role: 'assistant',
        content: "⚠️ **RAG Service Notice**: Unable to connect to backend help service. Please ensure FastAPI server is running on `http://localhost:8000`.",
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      };
      setMessages(prev => [...prev, errorMsg]);
    } finally {
      setLoading(false);
    }
  };

  const handleCopy = (id: string, text: string) => {
    navigator.clipboard.writeText(text);
    setCopiedId(id);
    setTimeout(() => setCopiedId(null), 2000);
  };

  const handleClearHistory = () => {
    setMessages([
      {
        id: `reset_${Date.now()}`,
        role: 'assistant',
        content: "Chat conversation cleared. Ask any question about **Defense & Military**, **Traditional & Cultural**, or **System Architecture**!",
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      }
    ]);
  };

  const isOnlineActive = Boolean(apiKey.trim());

  return (
    <div className="fixed bottom-6 right-6 z-50 flex flex-col items-end">
      {/* Floating Toggle Button */}
      <motion.button
        whileHover={{ scale: 1.08 }}
        whileTap={{ scale: 0.95 }}
        onClick={() => setIsOpen(!isOpen)}
        className="relative group flex items-center justify-center p-4 rounded-full bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-xl shadow-blue-500/25 border border-blue-400/40 hover:from-blue-500 hover:to-indigo-500 transition-all duration-300"
        aria-label="Toggle AI Help Chatbot"
      >
        <div className="relative">
          {isOpen ? <X className="w-6 h-6" /> : <Bot className="w-6 h-6" />}
          {!isOpen && (
            <span className="absolute -top-1 -right-1 flex h-3 w-3">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-3 w-3 bg-emerald-500"></span>
            </span>
          )}
        </div>
      </motion.button>

      {/* Floating Chat Modal Window */}
      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ opacity: 0, y: 20, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 20, scale: 0.95 }}
            transition={{ duration: 0.25, ease: 'easeOut' }}
            className="absolute bottom-16 right-0 w-[440px] max-w-[calc(100vw-32px)] h-[600px] max-h-[calc(100vh-120px)] flex flex-col rounded-2xl bg-[#0F172A]/95 backdrop-blur-xl border border-slate-700/60 shadow-2xl shadow-black/60 overflow-hidden"
          >
            {/* Header */}
            <div className="flex items-center justify-between px-4 py-3 bg-slate-900/90 border-b border-slate-800">
              <div className="flex items-center space-x-3">
                <div className="p-2 rounded-xl bg-blue-500/10 border border-blue-500/30 text-blue-400">
                  <Sparkles className="w-5 h-5" />
                </div>
                <div>
                  <div className="flex items-center space-x-2">
                    <h3 className="font-semibold text-sm text-slate-100">Sentinel AI Assistant</h3>
                    {isOnlineActive ? (
                      <span className="px-1.5 py-0.5 rounded text-[10px] font-medium bg-blue-500/20 text-blue-300 border border-blue-500/30 flex items-center gap-1">
                        <Zap className="w-3 h-3 text-amber-400" /> Online ({provider.toUpperCase()})
                      </span>
                    ) : (
                      <span className="px-1.5 py-0.5 rounded text-[10px] font-medium bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 flex items-center gap-1">
                        <ShieldCheck className="w-3 h-3" /> Offline RAG
                      </span>
                    )}
                  </div>
                  <p className="text-[11px] text-slate-400">Defense, Traditional & System Intelligence</p>
                </div>
              </div>

              <div className="flex items-center space-x-1">
                <button
                  onClick={() => setShowSettings(!showSettings)}
                  title="LLM API Key Settings"
                  className={`p-1.5 rounded-lg transition-colors ${
                    showSettings ? 'bg-blue-600 text-white' : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800'
                  }`}
                >
                  <Settings className="w-4 h-4" />
                </button>
                <button
                  onClick={handleClearHistory}
                  title="Clear Chat History"
                  className="p-1.5 rounded-lg text-slate-400 hover:text-slate-200 hover:bg-slate-800 transition-colors"
                >
                  <RefreshCw className="w-4 h-4" />
                </button>
                <button
                  onClick={() => setIsOpen(false)}
                  className="p-1.5 rounded-lg text-slate-400 hover:text-slate-200 hover:bg-slate-800 transition-colors"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>
            </div>

            {/* Settings Overlay Drawer */}
            <AnimatePresence>
              {showSettings && (
                <motion.div
                  initial={{ height: 0, opacity: 0 }}
                  animate={{ height: 'auto', opacity: 1 }}
                  exit={{ height: 0, opacity: 0 }}
                  className="p-4 bg-slate-900 border-b border-slate-800 space-y-3 text-xs overflow-hidden"
                >
                  <div className="flex items-center justify-between">
                    <span className="font-semibold text-slate-200 flex items-center gap-1.5">
                      <Key className="w-3.5 h-3.5 text-blue-400" /> Online LLM API Key Configuration
                    </span>
                    <button
                      onClick={() => setShowSettings(false)}
                      className="text-slate-400 hover:text-slate-200 text-[10px]"
                    >
                      Close
                    </button>
                  </div>

                  <div className="space-y-1">
                    <label className="text-[11px] text-slate-400 font-medium">Select Provider</label>
                    <div className="grid grid-cols-3 gap-1.5">
                      {['gemini', 'openai', 'groq'].map((p) => (
                        <button
                          key={p}
                          onClick={() => saveSettings(apiKey, p)}
                          className={`py-1.5 px-2 rounded-lg font-medium text-[11px] transition-colors border ${
                            provider === p
                              ? 'bg-blue-600/30 text-blue-300 border-blue-500'
                              : 'bg-slate-800 text-slate-400 border-slate-700 hover:text-slate-200'
                          }`}
                        >
                          {p === 'gemini' ? 'Google Gemini' : p === 'openai' ? 'OpenAI' : 'Groq AI'}
                        </button>
                      ))}
                    </div>
                  </div>

                  <div className="space-y-1">
                    <label className="text-[11px] text-slate-400 font-medium flex items-center justify-between">
                      <span>API Key ({provider.toUpperCase()})</span>
                      {apiKey && <span className="text-emerald-400 text-[10px]">✓ Key Saved</span>}
                    </label>
                    <div className="relative">
                      <input
                        type={showApiKey ? 'text' : 'password'}
                        value={apiKey}
                        onChange={(e) => saveSettings(e.target.value, provider)}
                        placeholder={`Enter your ${provider.toUpperCase()} API key...`}
                        className="w-full bg-slate-950 text-slate-100 placeholder-slate-600 text-xs rounded-xl pl-3 pr-8 py-2 border border-slate-700 outline-none focus:border-blue-500"
                      />
                      <button
                        type="button"
                        onClick={() => setShowApiKey(!showApiKey)}
                        className="absolute right-2.5 top-1/2 -translate-y-1/2 text-slate-500 hover:text-slate-300"
                      >
                        {showApiKey ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                      </button>
                    </div>
                  </div>

                  <p className="text-[10px] text-slate-400 leading-tight">
                    *Your key is kept locally in browser `localStorage`. When provided, RAG queries use online LLMs for real-time accurate answers on Defense & Traditional domain texts. Leave blank for 100% Offline RAG mode.
                  </p>
                </motion.div>
              )}
            </AnimatePresence>

            {/* Messages Area */}
            <div className="flex-1 overflow-y-auto p-4 space-y-4 text-xs">
              {messages.map((msg) => (
                <div
                  key={msg.id}
                  className={`flex flex-col ${msg.role === 'user' ? 'items-end' : 'items-start'}`}
                >
                  <div
                    className={`max-w-[88%] rounded-2xl px-4 py-3 border ${
                      msg.role === 'user'
                        ? 'bg-blue-600 text-white border-blue-500/40 rounded-br-none shadow-md shadow-blue-600/20'
                        : 'bg-slate-800/90 text-slate-200 border-slate-700/80 rounded-bl-none shadow-md'
                    }`}
                  >
                    {/* Header line for Bot */}
                    {msg.role === 'assistant' && (
                      <div className="flex items-center justify-between mb-1.5 pb-1 border-b border-slate-700/50 text-[10px] text-slate-400">
                        <span className="flex items-center gap-1 text-blue-400 font-medium">
                          <Cpu className="w-3 h-3" /> Sentinel AI {msg.mode?.includes('online') ? '⚡ Online' : '🛡️ Offline'}
                        </span>
                        <div className="flex items-center space-x-2">
                          {msg.confidence && (
                            <span className="text-emerald-400">
                              {(msg.confidence * 100).toFixed(0)}% match
                            </span>
                          )}
                          <button
                            onClick={() => handleCopy(msg.id, msg.content)}
                            className="hover:text-slate-200 transition-colors"
                            title="Copy response"
                          >
                            {copiedId === msg.id ? <Check className="w-3 h-3 text-emerald-400" /> : <Copy className="w-3 h-3" />}
                          </button>
                        </div>
                      </div>
                    )}

                    {/* Message Body formatting */}
                    <div className="whitespace-pre-wrap leading-relaxed">
                      {msg.content}
                    </div>

                    {/* Source Citations */}
                    {msg.sources && msg.sources.length > 0 && (
                      <div className="mt-3 pt-2 border-t border-slate-700/60 space-y-1">
                        <span className="text-[10px] font-medium text-blue-300 flex items-center gap-1">
                          <FileText className="w-3 h-3" /> Cited RAG Sources & Domain Knowledge:
                        </span>
                        <div className="flex flex-wrap gap-1.5 mt-1">
                          {msg.sources.map((src, i) => (
                            <span
                              key={i}
                              title={`${src.section} (Lines ${src.start_line}-${src.end_line})`}
                              className="px-2 py-0.5 rounded text-[10px] bg-slate-900/80 text-blue-300 border border-slate-700/80 flex items-center gap-1 truncate max-w-[180px]"
                            >
                              📄 {src.filename}
                            </span>
                          ))}
                        </div>
                      </div>
                    )}

                    {/* Follow-up Prompts */}
                    {msg.followUpQuestions && msg.followUpQuestions.length > 0 && (
                      <div className="mt-3 pt-2 border-t border-slate-700/60">
                        <span className="text-[10px] text-slate-400 font-medium">Suggested follow-ups:</span>
                        <div className="mt-1 space-y-1">
                          {msg.followUpQuestions.slice(0, 2).map((q, i) => (
                            <button
                              key={i}
                              onClick={() => handleSend(q)}
                              className="w-full text-left px-2 py-1 rounded bg-slate-900/50 hover:bg-slate-700/60 text-slate-300 hover:text-blue-300 border border-slate-700/50 transition-colors flex items-center justify-between text-[10px]"
                            >
                              <span>{q}</span>
                              <ChevronRight className="w-3 h-3 opacity-60" />
                            </button>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>

                  <span className="text-[9px] text-slate-500 mt-1 px-1">{msg.timestamp}</span>
                </div>
              ))}

              {/* Typing indicator */}
              {loading && (
                <div className="flex items-start space-x-2">
                  <div className="bg-slate-800 border border-slate-700 rounded-2xl rounded-bl-none px-4 py-3 text-slate-300 flex items-center space-x-2">
                    <Sparkles className="w-4 h-4 text-blue-400 animate-spin" />
                    <span className="text-xs text-slate-400">
                      {isOnlineActive ? `Querying ${provider.toUpperCase()} LLM with RAG context...` : 'Searching local RAG vector index...'}
                    </span>
                  </div>
                </div>
              )}

              <div ref={messagesEndRef} />
            </div>

            {/* Starter Prompts chips when conversation is short */}
            {messages.length <= 2 && (
              <div className="px-4 py-2 bg-slate-900/50 border-t border-slate-800/60">
                <span className="text-[10px] font-medium text-slate-400 flex items-center gap-1 mb-1.5">
                  <HelpCircle className="w-3 h-3 text-blue-400" /> Starter Questions:
                </span>
                <div className="flex flex-wrap gap-1.5">
                  {DEFAULT_STARTER_PROMPTS.map((prompt, idx) => (
                    <button
                      key={idx}
                      onClick={() => handleSend(prompt)}
                      className="px-2.5 py-1 rounded-full text-[10px] bg-slate-800/80 hover:bg-blue-600/30 text-slate-300 hover:text-blue-300 border border-slate-700/60 transition-colors"
                    >
                      {prompt}
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Input Box */}
            <div className="p-3 bg-slate-900 border-t border-slate-800 flex items-center space-x-2">
              <input
                type="text"
                value={inputQuery}
                onChange={(e) => setInputQuery(e.target.value)}
                onKeyDown={(e) => e.key === 'Enter' && handleSend()}
                placeholder="Ask about Defense, Dashain/Vesak, APIs..."
                className="flex-1 bg-slate-800/90 text-slate-100 placeholder-slate-500 text-xs rounded-xl px-3.5 py-2.5 outline-none border border-slate-700/60 focus:border-blue-500 transition-colors"
              />
              <button
                onClick={() => handleSend()}
                disabled={!inputQuery.trim() || loading}
                className="p-2.5 rounded-xl bg-blue-600 hover:bg-blue-500 disabled:opacity-40 disabled:hover:bg-blue-600 text-white transition-colors"
              >
                <Send className="w-4 h-4" />
              </button>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
};

export default FloatingChatbot;
