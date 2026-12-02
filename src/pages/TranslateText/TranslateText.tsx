import React, { useState } from 'react';
import { motion } from 'framer-motion';
import {
  Type, Globe, Zap, Languages, Cpu, Copy, ArrowRight, BookOpen, AlertCircle, Sparkles
} from 'lucide-react';
import { useNavigate } from 'react-router-dom';
import { translateText } from '../../utils/api';
import type { FullPipelineResponse } from '../../utils/api';

const sampleTexts = [
  {
    label: 'Nepali Defense & Dashain',
    text: 'दशैं र तिहारको अवसरमा नेपाली सेना र सशस्त्र प्रहरी बलले राष्ट्रिय सुरक्षा एवं सीमा सुरक्षा कडा पारेका छन्। रक्षा मन्त्रालयले जङ्गी अड्डा मार्फत विशेष आदेश जारी गरेको छ।',
  },
  {
    label: 'Sinhala Defense & Vesak',
    text: 'ශ්‍රී ලංකා යුද හමුදාව සහ ගුවන් හමුදාව ජාතික ආරක්ෂාව උදෙසා විශේෂ මෙහෙයුම ක්‍රියාත්මක කරයි. වෙසක් උත්සවය වෙනුවෙන් ආරක්ෂක අමාත්‍යාංශය මුරකාවල තර කර ඇත.',
  },
  {
    label: 'Ancient Inscription & Dynasty',
    text: 'प्राचीन शिलालेख मा मल्ल वंश र काठमाडौं राज्य को ऐतिहासिक अभिलेख कुँदिएको छ। पशुपतिनाथ मन्दिर परिसरमा राजा प्रताप मल्लको पालाको शिलालेख भेटिएको छ।',
  },
  {
    label: 'Sinhala Royal Kingdom',
    text: 'අනුරාධපුර රාජධානිය සහ පොළොන්නරුව රාජධානිය යුගයේ සෙල්ලිපිය සහ මහාවංශය මගින් ඓතිහාසික රාජවංශ තොරතුරු හෙළි වේ.',
  },
];

const TranslateText: React.FC = () => {
  const [inputText, setInputText] = useState('');
  const [selectedLang, setSelectedLang] = useState('auto');
  const [translating, setTranslating] = useState(false);
  const [pipelineData, setPipelineData] = useState<FullPipelineResponse | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const navigate = useNavigate();

  const handleTranslate = async () => {
    if (!inputText.trim()) return;
    setTranslating(true);
    setErrorMsg(null);

    try {
      const response = await translateText(inputText, selectedLang);
      setPipelineData(response);
    } catch (err: any) {
      console.error('Translation error:', err);
      setErrorMsg(err.message || 'Failed to connect to backend server. Ensure backend is running.');
    } finally {
      setTranslating(false);
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-5 max-w-5xl mx-auto"
    >
      <div>
        <h1 className="text-2xl font-display font-bold text-sentinel-text">Translate Text</h1>
        <p className="text-sm text-sentinel-textMuted mt-0.5">
          100% Offline Nepali & Sinhala AI Document Intelligence & Natural English Translation
        </p>
      </div>

      {/* Quick Samples */}
      <div className="glass-card p-4">
        <p className="text-xs text-sentinel-textMuted mb-2 font-semibold">Quick Test Samples:</p>
        <div className="flex flex-wrap gap-2">
          {sampleTexts.map((sample, i) => (
            <button
              key={i}
              onClick={() => {
                setInputText(sample.text);
                setPipelineData(null);
              }}
              className="text-xs px-3 py-1.5 rounded-lg transition-all hover:bg-sentinel-primary/15"
              style={{ background: 'rgba(0,229,255,0.06)', border: '1px solid rgba(0,229,255,0.12)', color: '#00E5FF' }}
            >
              {sample.label}
            </button>
          ))}
        </div>
      </div>

      {errorMsg && (
        <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-red-300 text-xs flex items-center gap-2">
          <AlertCircle size={16} />
          <span>{errorMsg}</span>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
        {/* Source Text Input */}
        <div className="glass-card p-5 space-y-3">
          <div className="flex items-center gap-2">
            <Type size={16} className="text-sentinel-primary" />
            <h2 className="text-sm font-semibold text-sentinel-text">Source Text</h2>
            {pipelineData && (
              <span className={`text-xs ml-auto px-2.5 py-1 rounded-md font-semibold flex items-center gap-1 ${
                pipelineData.status === 'unsupported_language' ? 'bg-amber-500/20 text-amber-300 border border-amber-500/30' : 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30'
              }`}>
                <Globe size={11} />
                {pipelineData.source_language} detected ({(pipelineData.language_confidence * 100).toFixed(1)}%)
              </span>
            )}
          </div>
          
          <div className="relative">
            <textarea
              value={inputText}
              onChange={(e) => {
                setInputText(e.target.value);
                if (pipelineData) setPipelineData(null);
              }}
              placeholder="Type or paste Nepali or Sinhala text here...&#10;&#10;Examples:&#10;• नेपाली: दशैं, तिहार, नेपाली सेना, पशुपतिनाथ, रक्षा मन्त्रालय...&#10;• සිංහල: වෙසක්, ශ්‍රී ලංකා යුද හමුදාව, අනුරාධපුර රාජධානිය, සෙල්ලිපිය..."
              className="glass-textarea w-full"
              style={{ minHeight: 220 }}
            />
            <div className="absolute bottom-3 right-3 text-xs font-mono text-sentinel-textMuted">
              {inputText.length} chars
            </div>
          </div>

          <div className="flex gap-2">
            <select
              value={selectedLang}
              onChange={(e) => setSelectedLang(e.target.value)}
              className="glass-select flex-1 text-sm"
            >
              <option value="auto">Auto-detect (Nepali / Sinhala)</option>
              <option value="npi_Deva">Nepali (नेपाली)</option>
              <option value="sin_Sinh">Sinhala (සිංහල)</option>
            </select>
            <button
              onClick={handleTranslate}
              disabled={!inputText.trim() || translating}
              className="btn-primary flex items-center gap-2"
            >
              {translating ? (
                <span className="animate-spin w-4 h-4 border-2 border-current border-t-transparent rounded-full" />
              ) : (
                <Zap size={16} />
              )}
              {translating ? 'Analyzing...' : 'Translate'}
            </button>
          </div>
        </div>

        {/* Translation Output */}
        <div className="glass-card p-5 space-y-3">
          <div className="flex items-center gap-2">
            <Languages size={16} className="text-sentinel-accent" />
            <h2 className="text-sm font-semibold text-sentinel-text">English Translation</h2>
            {pipelineData && (
              <span className="badge-accent text-xs ml-auto">
                {pipelineData.translation_model || 'IndicTrans2'}
              </span>
            )}
          </div>

          {pipelineData ? (
            <>
              {pipelineData.status === 'unsupported_language' ? (
                <div className="p-4 rounded-xl bg-amber-500/10 border border-amber-500/30 text-amber-200 text-sm leading-relaxed flex flex-col gap-2">
                  <div className="flex items-center gap-2 font-bold text-amber-300">
                    <AlertCircle size={18} />
                    <span>Unsupported Language</span>
                  </div>
                  <p>{pipelineData.translated_text}</p>
                </div>
              ) : (
                <div
                  className="rounded-xl p-4 text-sm leading-relaxed"
                  style={{
                    background: 'rgba(76,175,80,0.04)',
                    border: '1px solid rgba(76,175,80,0.12)',
                    color: '#E2E8F0',
                    minHeight: 180,
                    whiteSpace: 'pre-wrap',
                  }}
                >
                  {pipelineData.translated_text}
                </div>
              )}

              {/* Metadata Metrics */}
              <div className="grid grid-cols-3 gap-2">
                <div className="text-center p-2 rounded-lg bg-white/5">
                  <p className="text-xs font-mono font-bold text-cyan-400">{pipelineData.translation_model}</p>
                  <p className="text-xs text-sentinel-textMuted">Model</p>
                </div>
                <div className="text-center p-2 rounded-lg bg-white/5">
                  <p className="text-xs font-mono font-bold text-emerald-400">{(pipelineData.trust_score * 100).toFixed(1)}%</p>
                  <p className="text-xs text-sentinel-textMuted">Trust Score</p>
                </div>
                <div className="text-center p-2 rounded-lg bg-white/5">
                  <p className="text-xs font-mono font-bold text-amber-400">{pipelineData.total_time_ms}ms</p>
                  <p className="text-xs text-sentinel-textMuted">Time</p>
                </div>
              </div>

              <div className="flex gap-2">
                <button
                  onClick={() => navigator.clipboard.writeText(pipelineData.translated_text)}
                  className="btn-ghost flex-1 text-xs flex items-center justify-center gap-1.5 py-2"
                >
                  <Copy size={13} /> Copy Translation
                </button>
                <button
                  onClick={() => navigate('/translate-image')}
                  className="btn-primary flex-1 text-xs flex items-center justify-center gap-1.5 py-2"
                >
                  <ArrowRight size={13} /> Full Dashboard
                </button>
              </div>
            </>
          ) : (
            <div className="flex flex-col items-center justify-center text-center py-16 gap-3"
              style={{ minHeight: 220 }}>
              <div className="w-14 h-14 rounded-2xl flex items-center justify-center bg-sentinel-accent/10 border border-sentinel-accent/20">
                <Cpu size={24} className="text-sentinel-accent opacity-60" />
              </div>
              <p className="text-sm text-sentinel-textMuted">
                Translation output will appear here
              </p>
              <p className="text-xs text-sentinel-textMuted opacity-60">
                Powered by FastText + IndicTrans2 + Term Explanation Engine
              </p>
            </div>
          )}
        </div>
      </div>

      {/* Term Explanation Engine Panel */}
      {pipelineData && pipelineData.term_explanations && pipelineData.term_explanations.length > 0 && (
        <div className="glass-card p-5 space-y-3">
          <div className="flex items-center gap-2">
            <BookOpen size={16} className="text-amber-400" />
            <h2 className="text-sm font-semibold text-sentinel-text">Term Explanation Engine (Detected Terms)</h2>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3">
            {pipelineData.term_explanations.map((exp, idx) => (
              <div key={idx} className="p-3.5 rounded-xl border border-amber-500/20 bg-amber-500/5 space-y-1">
                <div className="flex items-center justify-between">
                  <span className="text-sm font-bold text-amber-300">{exp.original}</span>
                  <span className="text-xs px-2 py-0.5 rounded bg-amber-500/20 text-amber-200 border border-amber-500/30">{exp.category}</span>
                </div>
                <p className="text-xs font-semibold text-sentinel-text">→ {exp.translation}</p>
                <p className="text-xs text-sentinel-textMuted leading-relaxed pt-1">{exp.meaning}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* AI Insights Panel */}
      {pipelineData && pipelineData.insights && pipelineData.insights.length > 0 && (
        <div className="glass-card p-5 space-y-3">
          <div className="flex items-center gap-2">
            <Sparkles size={16} className="text-sentinel-primary" />
            <h2 className="text-sm font-semibold text-sentinel-text">AI Insights</h2>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-2.5">
            {pipelineData.insights.map((insight, idx) => (
              <div key={idx} className="flex items-center gap-2.5 p-2.5 rounded-lg bg-sentinel-primary/5 border border-sentinel-primary/20 text-xs text-sentinel-text font-medium">
                <span className="w-1.5 h-1.5 rounded-full bg-sentinel-primary flex-shrink-0" />
                {insight}
              </div>
            ))}
          </div>
        </div>
      )}
    </motion.div>
  );
};

export default TranslateText;
