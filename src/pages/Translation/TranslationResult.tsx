import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Globe, Cpu, Brain, Sparkles, CheckCircle,
  Download, Share2, Copy, FileJson, FileText, BookOpen

} from 'lucide-react';
import { mockOCRResult, mockTranslationResult, mockNERResult } from '../../data/mockData';
import CircularProgress from '../../components/ui/CircularProgress';

const mockSpecializedTerms = {
  "Festivals": ["Dashain", "Vesak"],
  "Organizations": ["Nepal Army", "Sri Lanka Army"],
  "Military Ranks": ["General", "Colonel"],
  "Border Terminology": ["Border Security"],
  "Stone Inscriptions": ["Stone Inscription"],
  "Kingdom Names": ["Kingdom of Kathmandu", "Anuradhapura Kingdom"]
};

const mockTermExplanations = [
  {
    original: "दशैं",
    translation: "Dashain",
    category: "Festivals",
    meaning: "Major Hindu festival celebrated in Nepal commemorating the victory of good over evil."
  },
  {
    original: "වෙසක්",
    translation: "Vesak",
    category: "Festivals",
    meaning: "Buddhist festival commemorating the birth, enlightenment and passing of Buddha."
  },
  {
    original: "नेपाली सेना",
    translation: "Nepal Army",
    category: "Organizations",
    meaning: "Official land military force of Nepal responsible for defense and national security."
  }
];

const mockAIInsights = [
  "Military document detected.",
  "Government notice detected.",
  "Historical inscription detected.",
  "Contains official department.",
  "Contains military rank.",
  "Contains border location."
];

const pipelineSteps = [
  { id: 1, label: 'Original Text / OCR', icon: FileText, color: '#7A8BA8', desc: 'Text extracted & post-OCR Unicode repaired' },
  { id: 2, label: 'Language Detection', icon: Globe, color: '#00E5FF', desc: 'FastText & Unicode LID • Nepali / Sinhala (99.2%)' },
  { id: 3, label: 'Term Explanation Engine', icon: BookOpen, color: '#FFC107', desc: '20 domain categories & contextual explanations' },
  { id: 4, label: 'Intelligent Chunk NMT', icon: Cpu, color: '#00E5FF', desc: '500-800 word chunking • IndicTrans2 / NLLB' },
  { id: 5, label: 'NER & AI Insights', icon: Sparkles, color: '#4CAF50', desc: 'Defense, Persons, IDs & Document Intelligence' },
  { id: 6, label: 'Final Translation', icon: CheckCircle, color: '#4CAF50', desc: 'Natural English translation complete' },
];

const NERColors: Record<string, string> = {
  PERSON: '#00E5FF',
  LOCATION: '#4CAF50',
  ORGANIZATION: '#FFC107',
  DATE: '#CE93D8',
  PHONE: '#FF5252',
  EMAIL: '#64B5F6',
  PASSPORT: '#FFB74D',
  MILITARY_UNIT: '#FF7043',
};

const TranslationResult: React.FC = () => {
  const [activeStep, setActiveStep] = useState(6);
  const [showNER, setShowNER] = useState(true);
  const [showTerms, setShowTerms] = useState(true);

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-5 max-w-5xl mx-auto"
    >
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-display font-bold text-sentinel-text">Document Intelligence Output</h1>
          <p className="text-sm text-sentinel-textMuted mt-0.5">
            Nepali / Sinhala → English Translation • Term Explanation Engine • AI Insights
          </p>
        </div>
        <div className="flex gap-2">
          <button className="btn-ghost text-xs flex items-center gap-2 py-2">
            <Download size={14} /> Export
          </button>
          <button className="btn-ghost text-xs flex items-center gap-2 py-2">
            <Share2 size={14} /> Share
          </button>
        </div>
      </div>

      {/* Metrics Banner */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
        <div className="glass-card p-3.5 text-center">
          <p className="text-xs text-sentinel-textMuted font-medium">Pages Processed</p>
          <p className="text-xl font-bold text-sentinel-primary mt-1">12 Pages</p>
        </div>
        <div className="glass-card p-3.5 text-center">
          <p className="text-xs text-sentinel-textMuted font-medium">Words Processed</p>
          <p className="text-xl font-bold text-sentinel-accent mt-1">3,450 Words</p>
        </div>
        <div className="glass-card p-3.5 text-center">
          <p className="text-xs text-sentinel-textMuted font-medium">Processing Time</p>
          <p className="text-xl font-bold text-amber-400 mt-1">1.42s</p>
        </div>
        <div className="glass-card p-3.5 text-center">
          <p className="text-xs text-sentinel-textMuted font-medium">Trust Score</p>
          <p className="text-xl font-bold text-emerald-400 mt-1">94.8%</p>
        </div>
      </div>

      {/* Pipeline visualization */}
      <div className="glass-card p-5">
        <h2 className="text-sm font-semibold text-sentinel-text mb-4">Pipeline Workflow</h2>
        <div className="flex flex-col gap-1">
          {pipelineSteps.map((step, i) => (
            <div key={step.id}>
              <motion.div
                whileHover={{ x: 3 }}
                onClick={() => setActiveStep(step.id)}
                className={`flex items-center gap-3 p-3 rounded-xl cursor-pointer transition-all duration-200 ${
                  step.id <= activeStep ? 'pipeline-step completed' : 'pipeline-step'
                } ${step.id === activeStep ? 'active' : ''}`}
                style={step.id === activeStep ? { borderColor: `${step.color}50`, background: `${step.color}06` } : {}}
              >
                <div
                  className="w-8 h-8 rounded-lg flex items-center justify-center flex-shrink-0"
                  style={{ background: `${step.color}15`, border: `1px solid ${step.color}30` }}
                >
                  {step.id <= activeStep ? (
                    <CheckCircle size={15} style={{ color: step.color }} />
                  ) : (
                    <step.icon size={15} style={{ color: step.color, opacity: 0.4 }} />
                  )}
                </div>
                <div className="flex-1">
                  <p className="text-sm font-semibold text-sentinel-text">{step.label}</p>
                  {step.id <= activeStep && (
                    <p className="text-xs text-sentinel-textMuted">{step.desc}</p>
                  )}
                </div>
                {step.id <= activeStep && (
                  <span className="badge-accent text-xs">✓</span>
                )}
              </motion.div>
              {i < pipelineSteps.length - 1 && (
                <div className="pipeline-connector" />
              )}
            </div>
          ))}
        </div>
      </div>

      {/* Side by side text */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div className="glass-card p-5">
          <div className="flex items-center gap-2 mb-3">
            <div className="w-6 h-6 rounded-lg flex items-center justify-center"
              style={{ background: 'rgba(0,229,255,0.1)' }}>
              <Globe size={14} className="text-sentinel-primary" />
            </div>
            <h3 className="text-sm font-semibold text-sentinel-text">OCR Extracted Text (Nepali / Sinhala)</h3>
          </div>
          <div
            className="rounded-xl p-4 font-mono text-sm leading-relaxed"
            style={{
              background: 'rgba(0,0,0,0.3)',
              border: '1px solid rgba(255,255,255,0.05)',
              color: '#A0AEC0',
              minHeight: 160,
              whiteSpace: 'pre-wrap',
            }}
          >
            {mockOCRResult.text}
          </div>
        </div>
        <div className="glass-card p-5">
          <div className="flex items-center gap-2 mb-3">
            <div className="w-6 h-6 rounded-lg flex items-center justify-center"
              style={{ background: 'rgba(76,175,80,0.1)' }}>
              <CheckCircle size={14} className="text-sentinel-accent" />
            </div>
            <h3 className="text-sm font-semibold text-sentinel-text">English Translation</h3>
            <span className="badge-accent text-xs ml-auto">IndicTrans2 (Natural)</span>
          </div>
          <div
            className="rounded-xl p-4 text-sm leading-relaxed"
            style={{
              background: 'rgba(76,175,80,0.04)',
              border: '1px solid rgba(76,175,80,0.12)',
              color: '#E2E8F0',
              minHeight: 160,
              whiteSpace: 'pre-wrap',
            }}
          >
            {mockTranslationResult.aiTranslation}
          </div>
        </div>
      </div>

      {/* Term Explanation Engine Panel */}
      <div className="glass-card p-5">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center gap-2">
            <BookOpen size={16} className="text-amber-400" />
            <h2 className="text-sm font-semibold text-sentinel-text">Term Explanation Engine</h2>
          </div>
          <button
            onClick={() => setShowTerms(!showTerms)}
            className="badge-primary text-xs cursor-pointer"
          >
            {showTerms ? 'Collapse ▲' : 'Expand ▼'}
          </button>
        </div>

        {showTerms && (
          <div className="space-y-3">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
              {mockTermExplanations.map((item, idx) => (
                <div key={idx} className="p-3.5 rounded-xl border border-amber-500/20 bg-amber-500/5 space-y-1">
                  <div className="flex items-center justify-between">
                    <span className="text-sm font-bold text-amber-300">{item.original}</span>
                    <span className="text-xs px-2 py-0.5 rounded bg-amber-500/20 text-amber-200 border border-amber-500/30">{item.category}</span>
                  </div>
                  <p className="text-xs font-semibold text-sentinel-text">→ {item.translation}</p>
                  <p className="text-xs text-sentinel-textMuted leading-relaxed pt-1">{item.meaning}</p>
                </div>
              ))}
            </div>

            {/* Categorized Specialized Terms */}
            <div className="pt-3 border-t border-white/10">
              <h3 className="text-xs font-semibold text-sentinel-textMuted uppercase tracking-wider mb-2">Categorized Specialized Terms (20 Domains)</h3>
              <div className="flex flex-wrap gap-2">
                {Object.entries(mockSpecializedTerms).map(([category, terms]) => (
                  <div key={category} className="text-xs p-2 rounded-lg bg-sentinel-surface border border-white/5 flex items-center gap-2">
                    <span className="font-semibold text-sentinel-primary">{category}:</span>
                    <span className="text-sentinel-text">{terms.join(', ')}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </div>

      {/* AI Insights Panel */}
      <div className="glass-card p-5">
        <div className="flex items-center gap-2 mb-3">
          <Brain size={16} className="text-sentinel-primary" />
          <h2 className="text-sm font-semibold text-sentinel-text">AI Insights</h2>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-2.5">
          {mockAIInsights.map((insight, idx) => (
            <div key={idx} className="flex items-center gap-2.5 p-2.5 rounded-lg bg-sentinel-primary/5 border border-sentinel-primary/20 text-xs text-sentinel-text font-medium">
              <span className="w-1.5 h-1.5 rounded-full bg-sentinel-primary flex-shrink-0" />
              {insight}
            </div>
          ))}
        </div>
      </div>

      {/* Quality metrics */}
      <div className="glass-card p-5">
        <h2 className="text-sm font-semibold text-sentinel-text mb-4">Quality Scores & Performance Metrics</h2>
        <div className="flex flex-wrap gap-8 justify-around">
          <CircularProgress
            value={mockOCRResult.confidence}
            size={110}
            strokeWidth={8}
            color="#00E5FF"
            label="OCR Accuracy"
            sublabel="PaddleOCR"
          />
          <CircularProgress
            value={mockTranslationResult.translationQuality}
            size={110}
            strokeWidth={8}
            color="#4CAF50"
            label="Translation Quality"
            sublabel="IndicTrans2"
          />
          <CircularProgress
            value={99}
            size={110}
            strokeWidth={8}
            color="#FFC107"
            label="Lang Confidence"
            sublabel="FastText LID"
          />
          <CircularProgress
            value={95}
            size={110}
            strokeWidth={8}
            color="#CE93D8"
            label="Trust Score"
            sublabel="Overall"
          />
        </div>
      </div>

      {/* NER Panel */}
      <div className="glass-card p-5">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-sm font-semibold text-sentinel-text">Named Entity Recognition (NER)</h2>
          <button
            onClick={() => setShowNER(!showNER)}
            className="badge-primary text-xs cursor-pointer"
          >
            {showNER ? 'Collapse ▲' : 'Expand ▼'}
          </button>
        </div>

        <AnimatePresence>
          {showNER && (
            <motion.div
              initial={{ height: 0, opacity: 0 }}
              animate={{ height: 'auto', opacity: 1 }}
              exit={{ height: 0, opacity: 0 }}
              className="overflow-hidden"
            >
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                {mockNERResult.entities.map(entity => (
                  <motion.div
                    key={entity.id}
                    whileHover={{ x: 4, scale: 1.01 }}
                    className="flex items-center gap-3 p-3 rounded-xl cursor-pointer"
                    style={{
                      background: `${NERColors[entity.type] || '#7A8BA8'}0A`,
                      border: `1px solid ${NERColors[entity.type] || '#7A8BA8'}25`,
                    }}
                  >
                    <div
                      className="px-2 py-1 rounded-lg text-xs font-bold flex-shrink-0"
                      style={{
                        background: `${NERColors[entity.type] || '#7A8BA8'}20`,
                        color: NERColors[entity.type] || '#7A8BA8',
                      }}
                    >
                      {entity.type}
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-sentinel-text truncate">{entity.text}</p>
                    </div>
                    <div className="flex-shrink-0 text-xs font-mono"
                      style={{ color: NERColors[entity.type] }}>
                      {(entity.confidence * 100).toFixed(0)}%
                    </div>
                  </motion.div>
                ))}
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>

      {/* Export */}
      <div className="glass-card p-5">
        <h2 className="text-sm font-semibold text-sentinel-text mb-4">Export Results</h2>
        <div className="flex flex-wrap gap-3">
          {[
            { label: 'Export as TXT', icon: FileText, desc: 'Plain text translation' },
            { label: 'Export as JSON', icon: FileJson, desc: 'Full structured result' },
            { label: 'Export as PDF', icon: Download, desc: 'Formatted report' },
            { label: 'Copy to Clipboard', icon: Copy, desc: 'Quick copy' },
          ].map((btn, i) => (
            <motion.button
              key={i}
              whileHover={{ scale: 1.03, y: -1 }}
              whileTap={{ scale: 0.98 }}
              className="btn-ghost flex items-center gap-2 text-xs"
              onClick={() => navigator.clipboard.writeText(mockTranslationResult.aiTranslation)}
            >
              <btn.icon size={14} />
              {btn.label}
            </motion.button>
          ))}
        </div>
      </div>
    </motion.div>
  );
};

export default TranslationResult;

