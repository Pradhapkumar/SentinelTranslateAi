import React from 'react';
import { motion } from 'framer-motion';
import { Globe, Shield, Zap, GitBranch } from 'lucide-react';

const techCategories = [
  {
    title: 'Frontend',
    color: '#00E5FF',
    items: [
      { name: 'React 18', desc: 'Component UI framework' },
      { name: 'Vite 5', desc: 'Build tool & dev server' },
      { name: 'TypeScript', desc: 'Type-safe JavaScript' },
      { name: 'TailwindCSS', desc: 'Utility-first CSS' },
      { name: 'Framer Motion', desc: 'Animation library' },
      { name: 'Recharts', desc: 'Data visualization' },
      { name: 'Lucide React', desc: 'Icon system' },
    ],
  },
  {
    title: 'Backend',
    color: '#4CAF50',
    items: [
      { name: 'FastAPI', desc: 'Python async REST API' },
      { name: 'SQLite', desc: 'Embedded database' },
      { name: 'PyMuPDF', desc: 'PDF text extraction' },
      { name: 'OpenCV', desc: 'Image preprocessing' },
    ],
  },
  {
    title: 'AI Models',
    color: '#FFC107',
    items: [
      { name: 'PaddleOCR v2.7', desc: 'Multi-language OCR engine' },
      { name: 'IndicTrans2', desc: 'Indian language NMT model' },
      { name: 'NLLB-200', desc: 'Meta 200-language model' },
      { name: 'Gemma 2B', desc: 'Context enhancement LLM' },
      { name: 'FastText LID', desc: 'Language identification' },
    ],
  },
];

const archNodes = [
  { id: 'ui', label: 'React UI', x: 50, y: 10, color: '#00E5FF' },
  { id: 'api', label: 'FastAPI', x: 50, y: 35, color: '#4CAF50' },
  { id: 'ocr', label: 'PaddleOCR', x: 15, y: 60, color: '#FFC107' },
  { id: 'nmt', label: 'IndicTrans2', x: 50, y: 60, color: '#00E5FF' },
  { id: 'ner', label: 'NER Engine', x: 85, y: 60, color: '#CE93D8' },
  { id: 'db', label: 'SQLite', x: 30, y: 85, color: '#FF5252' },
  { id: 'kb', label: 'Knowledge Base', x: 70, y: 85, color: '#FFB74D' },
];

const AboutPage: React.FC = () => (
  <motion.div
    initial={{ opacity: 0, y: 10 }}
    animate={{ opacity: 1, y: 0 }}
    className="space-y-6 max-w-5xl"
  >
    {/* Header */}
    <div className="glass-card p-8 text-center">
      <div className="w-16 h-16 rounded-2xl mx-auto mb-4 flex items-center justify-center"
        style={{ background: 'linear-gradient(135deg,rgba(0,229,255,0.15),rgba(76,175,80,0.1))', border: '1px solid rgba(0,229,255,0.3)' }}>
        <Globe size={32} className="text-sentinel-primary" />
      </div>
      <h1 className="text-3xl font-display font-black text-white mb-2">SentinelTranslate AI</h1>
      <p className="text-sentinel-primary font-mono text-sm mb-3">
        Secure Offline AI-Powered Multilingual Intelligence Translation Platform
      </p>
      <p className="text-sentinel-textMuted max-w-2xl mx-auto">
        A world-class prototype built for the Smart India Hackathon 2026. Designed to enable 
        defense, intelligence, and government organizations to process, translate, and analyze 
        multilingual documents in a fully offline, air-gapped environment.
      </p>
      <div className="flex flex-wrap justify-center gap-2 mt-4">
        <span className="badge-primary">SIH 2026</span>
        <span className="badge-accent">Problem ID: SIH-2847</span>
        <span className="badge-primary">v1.0.0-beta</span>
      </div>
    </div>

    {/* Architecture diagram */}
    <div className="glass-card p-5">
      <div className="flex items-center gap-2 mb-4">
        <GitBranch size={16} className="text-sentinel-primary" />
        <h2 className="text-sm font-semibold text-sentinel-text">System Architecture</h2>
      </div>
      <div className="relative rounded-xl overflow-hidden" style={{ height: 260, background: 'rgba(0,0,0,0.3)', border: '1px solid rgba(0,229,255,0.08)' }}>
        <svg width="100%" height="100%" viewBox="0 0 100 100" preserveAspectRatio="none">
          {/* Connection lines */}
          <line x1="50" y1="18" x2="50" y2="33" stroke="rgba(0,229,255,0.2)" strokeWidth="0.5" />
          <line x1="50" y1="43" x2="15" y2="57" stroke="rgba(0,229,255,0.2)" strokeWidth="0.5" />
          <line x1="50" y1="43" x2="50" y2="57" stroke="rgba(0,229,255,0.2)" strokeWidth="0.5" />
          <line x1="50" y1="43" x2="85" y2="57" stroke="rgba(0,229,255,0.2)" strokeWidth="0.5" />
          <line x1="15" y1="67" x2="30" y2="82" stroke="rgba(0,229,255,0.1)" strokeWidth="0.5" />
          <line x1="50" y1="67" x2="70" y2="82" stroke="rgba(0,229,255,0.1)" strokeWidth="0.5" />
        </svg>
        {archNodes.map(node => (
          <motion.div
            key={node.id}
            initial={{ opacity: 0, scale: 0 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ delay: archNodes.indexOf(node) * 0.1 }}
            whileHover={{ scale: 1.1 }}
            style={{
              position: 'absolute',
              left: `${node.x}%`,
              top: `${node.y}%`,
              transform: 'translate(-50%, -50%)',
            }}
          >
            <div
              className="px-3 py-1.5 rounded-lg text-xs font-semibold font-mono whitespace-nowrap"
              style={{
                background: `${node.color}15`,
                border: `1px solid ${node.color}40`,
                color: node.color,
                boxShadow: `0 0 10px ${node.color}20`,
              }}
            >
              {node.label}
            </div>
          </motion.div>
        ))}
      </div>
    </div>

    {/* Tech stack */}
    <div>
      <h2 className="text-sm font-semibold text-sentinel-text mb-4">Technology Stack</h2>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {techCategories.map((cat, ci) => (
          <motion.div
            key={ci}
            initial={{ opacity: 0, y: 15 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: ci * 0.1 }}
            className="glass-card p-4"
            style={{ borderColor: `${cat.color}20` }}
          >
            <h3 className="text-xs font-bold mb-3 uppercase tracking-wider" style={{ color: cat.color }}>
              {cat.title}
            </h3>
            <div className="space-y-2">
              {cat.items.map((item, ii) => (
                <div key={ii} className="flex items-center justify-between">
                  <span className="text-sm font-medium text-sentinel-text">{item.name}</span>
                  <span className="text-xs text-sentinel-textMuted">{item.desc}</span>
                </div>
              ))}
            </div>
          </motion.div>
        ))}
      </div>
    </div>

    {/* Future scope */}
    <div className="glass-card p-5">
      <div className="flex items-center gap-2 mb-4">
        <Zap size={16} className="text-sentinel-warning" />
        <h2 className="text-sm font-semibold text-sentinel-text">Future Scope</h2>
      </div>
      <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
        {[
          'Real-time video subtitle translation',
          'Speech-to-text + translation pipeline',
          'Multilingual document comparison',
          'Custom model fine-tuning interface',
          'Hardware Security Module (HSM) support',
          'Multi-user role-based access control',
          'Edge deployment on ARM devices',
          'Satellite communication integration',
          'Cross-document entity linking',
        ].map((f, i) => (
          <div key={i} className="flex items-start gap-2 p-3 rounded-xl"
            style={{ background: 'rgba(255,255,255,0.03)', border: '1px solid rgba(255,255,255,0.05)' }}>
            <div className="w-1.5 h-1.5 rounded-full bg-sentinel-primary mt-1.5 flex-shrink-0" />
            <p className="text-xs text-sentinel-textMuted">{f}</p>
          </div>
        ))}
      </div>
    </div>

    {/* Team */}
    <div className="glass-card p-5 text-center">
      <Shield size={24} className="text-sentinel-primary mx-auto mb-3" />
      <p className="text-sm font-semibold text-sentinel-text">Sensational AI Multilingual Platform</p>
      <p className="text-xs text-sentinel-textMuted mt-1">
        Defense & Intelligence Track • Team Sentinel
      </p>
    </div>
  </motion.div>
);

export default AboutPage;
