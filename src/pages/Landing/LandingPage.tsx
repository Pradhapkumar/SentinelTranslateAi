import React, { useRef } from 'react';
import { motion } from 'framer-motion';
import { useNavigate } from 'react-router-dom';
import {
  WifiOff, Shield, Zap, Lock, Globe, Eye, ArrowRight,
  CheckCircle, Cpu, Database, Play, Layers
} from 'lucide-react';
import ParticleBackground from '../../components/animations/ParticleBackground';
import WorldMap from '../../components/animations/WorldMap';
import RadarSweep from '../../components/animations/RadarSweep';
import TypingAnimation from '../../components/animations/TypingAnimation';
import AnimatedCounter from '../../components/animations/AnimatedCounter';

const features = [
  { icon: WifiOff, label: '100% Offline', desc: 'Air-gapped ready', color: '#4CAF50' },
  { icon: Shield, label: 'Secure', desc: 'Encrypted storage', color: '#00E5FF' },
  { icon: Cpu, label: 'AI Powered', desc: 'IndicTrans2 + NLLB', color: '#00E5FF' },
  { icon: Zap, label: 'Fast', desc: '<3s processing', color: '#FFC107' },
  { icon: Lock, label: 'Private', desc: 'No data leaves', color: '#4CAF50' },
  { icon: Eye, label: 'Mission Ready', desc: 'Defense grade', color: '#00E5FF' },
];

const stats = [
  { value: 22, suffix: '+', label: 'Indian Languages', decimals: 0 },
  { value: 99.2, suffix: '%', label: 'OCR Accuracy', decimals: 1 },
  { value: 3, suffix: 's', label: 'Avg. Processing', decimals: 0 },
  { value: 100, suffix: '%', label: 'Offline', decimals: 0 },
];

const LandingPage: React.FC = () => {
  const navigate = useNavigate();
  const featuresRef = useRef<HTMLDivElement>(null);

  const scrollToFeatures = () => {
    featuresRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  return (
    <div className="min-h-screen overflow-x-hidden" style={{ background: '#030810' }}>
      
      {/* ===== HERO SECTION ===== */}
      <section className="relative min-h-screen flex flex-col items-center justify-center overflow-hidden">
        {/* Grid background */}
        <div className="absolute inset-0 grid-bg opacity-80" />
        
        {/* Particle network */}
        <ParticleBackground />

        {/* Scan line */}
        <div className="scan-line" style={{ zIndex: 2 }} />

        {/* Top HUD bar */}
        <div
          className="absolute top-0 left-0 right-0 flex items-center justify-between px-8 py-4 z-20"
          style={{ borderBottom: '1px solid rgba(0,229,255,0.08)' }}
        >
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg flex items-center justify-center"
              style={{ background: 'rgba(0,229,255,0.1)', border: '1px solid rgba(0,229,255,0.3)' }}>
              <Globe size={16} className="text-sentinel-primary" />
            </div>
            <span className="font-display font-bold text-sentinel-primary tracking-wider text-sm">
              SENTINELTRANSLATE AI
            </span>
          </div>
          <div className="flex items-center gap-4">
            <div className="flex items-center gap-2">
              <span className="status-online" />
              <span className="text-xs font-mono text-sentinel-accent">OFFLINE MODE ACTIVE</span>
            </div>
            <button
              onClick={() => navigate('/dashboard')}
              className="btn-primary text-xs px-4 py-2"
            >
              Launch Platform
            </button>
          </div>
        </div>

        {/* Main hero content */}
        <div className="relative z-10 text-center px-6 max-w-5xl mx-auto">
          {/* Badge */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.1 }}
            className="inline-flex items-center gap-2 px-4 py-2 rounded-full mb-6"
            style={{ background: 'rgba(0,229,255,0.08)', border: '1px solid rgba(0,229,255,0.2)' }}
          >
            <span className="status-online" />
            <span className="text-xs font-mono text-sentinel-primary tracking-wider">
              SMART INDIA HACKATHON 2026 • PROBLEM ID: SIH-2847
            </span>
          </motion.div>

          {/* Title */}
          <motion.h1
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2, duration: 0.8 }}
            className="font-display font-black mb-4 leading-none tracking-tight"
            style={{ fontSize: 'clamp(2.5rem, 6vw, 4.5rem)' }}
          >
            <span className="text-white">SENTINEL</span>
            <br />
            <span
              className="text-glow-primary"
              style={{
                background: 'linear-gradient(135deg, #00E5FF, #4CAF50)',
                WebkitBackgroundClip: 'text',
                WebkitTextFillColor: 'transparent',
              }}
            >
              TRANSLATE AI
            </span>
          </motion.h1>

          {/* Tagline typing */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.5 }}
            className="mb-8"
          >
            <p className="text-lg text-sentinel-textMuted mb-2">
              Secure Offline AI-Powered
            </p>
            <div className="text-2xl font-semibold font-display" style={{ color: '#00E5FF', minHeight: 40 }}>
              <TypingAnimation
                texts={[
                  'Multilingual Intelligence Translation',
                  'OCR + NMT for 22+ Indian Languages',
                  'Air-Gapped Defense Platform',
                  'Mission-Critical Document Processing',
                ]}
                speed={50}
              />
            </div>
          </motion.div>

          {/* CTA Buttons */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.7 }}
            className="flex flex-wrap items-center justify-center gap-4 mb-12"
          >
            <motion.button
              whileHover={{ scale: 1.04, boxShadow: '0 10px 40px rgba(0,229,255,0.4)' }}
              whileTap={{ scale: 0.98 }}
              onClick={() => navigate('/dashboard')}
              className="flex items-center gap-2 px-8 py-4 rounded-xl font-bold text-sm font-display"
              style={{
                background: 'linear-gradient(135deg,#00E5FF,#00B8D9)',
                color: '#0B1220',
                boxShadow: '0 4px 20px rgba(0,229,255,0.3)',
              }}
            >
              <Zap size={18} />
              Launch Platform
              <ArrowRight size={16} />
            </motion.button>
            
            <motion.button
              whileHover={{ scale: 1.03 }}
              whileTap={{ scale: 0.98 }}
              onClick={() => navigate('/translate-image')}
              className="flex items-center gap-2 px-8 py-4 rounded-xl font-bold text-sm font-display btn-ghost"
            >
              <Play size={16} />
              View Demo
            </motion.button>

            <motion.button
              whileHover={{ scale: 1.03 }}
              whileTap={{ scale: 0.98 }}
              onClick={scrollToFeatures}
              className="flex items-center gap-2 px-8 py-4 rounded-xl font-bold text-sm font-display"
              style={{
                background: 'rgba(255,255,255,0.04)',
                border: '1px solid rgba(255,255,255,0.1)',
                color: '#E2E8F0',
              }}
            >
              <Layers size={16} />
              Architecture
            </motion.button>
          </motion.div>

          {/* Feature pills */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.9 }}
            className="flex flex-wrap justify-center gap-3"
          >
            {features.map((f, i) => (
              <motion.div
                key={i}
                initial={{ opacity: 0, scale: 0.8 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: 0.9 + i * 0.08 }}
                whileHover={{ scale: 1.06, y: -2 }}
                className="flex items-center gap-2 px-4 py-2.5 rounded-xl cursor-default"
                style={{
                  background: `${f.color}12`,
                  border: `1px solid ${f.color}30`,
                }}
              >
                <f.icon size={15} style={{ color: f.color }} />
                <div className="text-left">
                  <p className="text-xs font-bold" style={{ color: f.color }}>{f.label}</p>
                  <p className="text-xs text-sentinel-textMuted leading-none">{f.desc}</p>
                </div>
              </motion.div>
            ))}
          </motion.div>
        </div>

        {/* Radar in corner */}
        <div className="absolute bottom-8 right-8 z-10 hidden lg:block">
          <RadarSweep size={160} />
        </div>

        {/* HUD corner decorations */}
        <div className="absolute top-20 left-6 z-10 hidden lg:block">
          <div className="font-mono text-xs text-sentinel-primary/40 space-y-1">
            <div>LAT: 28.6139° N</div>
            <div>LON: 77.2090° E</div>
            <div>ALT: 216m MSL</div>
            <div>SEC: CLASSIFIED</div>
          </div>
        </div>

        <div className="absolute top-20 right-6 z-10 hidden lg:block">
          <div className="font-mono text-xs text-right text-sentinel-primary/40 space-y-1">
            <div>THREAT: NONE</div>
            <div>STATUS: SECURE</div>
            <div>LINK: AIR-GAPPED</div>
            <div>MODE: OFFLINE</div>
          </div>
        </div>

        {/* Scroll indicator */}
        <motion.div
          animate={{ y: [0, 8, 0] }}
          transition={{ repeat: Infinity, duration: 2 }}
          className="absolute bottom-6 left-1/2 -translate-x-1/2 z-10"
        >
          <div className="flex flex-col items-center gap-2">
            <span className="text-xs font-mono text-sentinel-textMuted">SCROLL TO EXPLORE</span>
            <div
              className="w-5 h-8 rounded-full border border-sentinel-primary/30 flex justify-center pt-1.5"
            >
              <div className="w-1 h-2 bg-sentinel-primary rounded-full" />
            </div>
          </div>
        </motion.div>
      </section>

      {/* ===== WORLD MAP SECTION ===== */}
      <section className="relative py-16 overflow-hidden">
        <div className="absolute inset-0" style={{ background: 'rgba(0,0,0,0.3)' }} />
        <div className="relative z-10 max-w-7xl mx-auto px-6">
          <div className="text-center mb-8">
            <span className="badge-primary mb-3 inline-block">GLOBAL INTELLIGENCE NETWORK</span>
            <h2 className="text-3xl font-display font-bold text-white">
              Mission Control — Worldwide Coverage
            </h2>
          </div>
          
          <div className="relative rounded-2xl overflow-hidden hud-border"
            style={{ background: 'rgba(0,0,0,0.4)', minHeight: 350 }}>
            <WorldMap />
            
            {/* HUD overlays */}
            <div className="absolute top-4 left-4">
              <div className="flex items-center gap-2 px-3 py-1.5 rounded-lg"
                style={{ background: 'rgba(0,0,0,0.6)', border: '1px solid rgba(0,229,255,0.15)' }}>
                <span className="status-online" />
                <span className="text-xs font-mono text-sentinel-textMuted">LIVE INTELLIGENCE NODES</span>
              </div>
            </div>
            <div className="absolute bottom-4 right-4">
              <div className="text-right font-mono text-xs text-sentinel-primary/50">
                <div>NODES: 6 ACTIVE</div>
                <div>COVERAGE: GLOBAL</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ===== STATS SECTION ===== */}
      <section className="py-16">
        <div className="max-w-5xl mx-auto px-6">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
            {stats.map((s, i) => (
              <motion.div
                key={i}
                initial={{ opacity: 0, y: 30 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.1 }}
                className="glass-card p-6 text-center"
              >
                <p className="text-4xl font-display font-black text-sentinel-primary mb-2">
                  <AnimatedCounter
                    target={s.value}
                    suffix={s.suffix}
                    decimals={s.decimals}
                  />
                </p>
                <p className="text-sm text-sentinel-textMuted">{s.label}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ===== FEATURES SECTION ===== */}
      <section ref={featuresRef} className="py-16">
        <div className="max-w-7xl mx-auto px-6">
          <div className="text-center mb-12">
            <span className="badge-primary mb-3 inline-block">CAPABILITIES</span>
            <h2 className="text-3xl font-display font-bold text-white mb-3">
              What SentinelTranslate AI Offers
            </h2>
            <p className="text-sentinel-textMuted max-w-xl mx-auto">
              A complete intelligence translation pipeline designed for defense-grade operations
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
            {[
              {
                icon: Cpu, title: 'AI-Powered OCR',
                desc: 'PaddleOCR + OpenCV pipeline extracts text from handwritten, printed, or low-quality images with 99%+ accuracy.',
                color: '#00E5FF',
              },
              {
                icon: Globe, title: '22+ Indian Languages',
                desc: 'Supports Devanagari, Bengali, Tamil, Telugu, Kannada, Malayalam, Urdu, Arabic and more via IndicTrans2.',
                color: '#4CAF50',
              },
              {
                icon: Lock, title: 'Air-Gapped Security',
                desc: 'Zero cloud dependency. All processing happens locally. Encrypted SQLite storage. No data leaves the device.',
                color: '#4CAF50',
              },
              {
                icon: Database, title: 'Translation Memory',
                desc: 'Intelligent caching of previous translations for instant recall and consistency across documents.',
                color: '#FFC107',
              },
              {
                icon: Eye, title: 'NER Entity Extraction',
                desc: 'Named Entity Recognition identifies persons, locations, organizations, dates, passport numbers, and IDs.',
                color: '#00E5FF',
              },
              {
                icon: Shield, title: 'Audit & Compliance',
                desc: 'Privacy-safe audit logs. Only metadata is stored — no document content. Full chain-of-custody tracking.',
                color: '#00E5FF',
              },
            ].map((f, i) => (
              <motion.div
                key={i}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.1 }}
                whileHover={{ y: -4, scale: 1.02 }}
                className="glass-card p-6 cursor-default group"
                style={{ borderColor: `${f.color}15` }}
              >
                <div className="w-12 h-12 rounded-xl flex items-center justify-center mb-4"
                  style={{ background: `${f.color}15`, border: `1px solid ${f.color}25` }}>
                  <f.icon size={22} style={{ color: f.color }} />
                </div>
                <h3 className="text-base font-bold text-sentinel-text mb-2 group-hover:text-sentinel-primary transition-colors">
                  {f.title}
                </h3>
                <p className="text-sm text-sentinel-textMuted leading-relaxed">{f.desc}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ===== WORKFLOW SECTION ===== */}
      <section className="py-16">
        <div className="max-w-4xl mx-auto px-6">
          <div className="text-center mb-12">
            <span className="badge-primary mb-3 inline-block">PIPELINE</span>
            <h2 className="text-3xl font-display font-bold text-white">
              Translation Workflow
            </h2>
          </div>

          <div className="space-y-3">
            {[
              { step: '01', label: 'Upload Document', desc: 'Image, PDF, or raw text', icon: '📄' },
              { step: '02', label: 'OCR Processing', desc: 'PaddleOCR + OpenCV extraction', icon: '🔬' },
              { step: '03', label: 'Unicode Detection', desc: 'Script & encoding analysis', icon: '🔤' },
              { step: '04', label: 'Language Detection', desc: 'FastText LID model', icon: '🌐' },
              { step: '05', label: 'Translation Memory', desc: 'Cache lookup & retrieval', icon: '🧠' },
              { step: '06', label: 'AI Translation', desc: 'IndicTrans2 / NLLB-200', icon: '⚡' },
              { step: '07', label: 'Context Enhancement', desc: 'Gemma 2B post-processing', icon: '✨' },
              { step: '08', label: 'NER Extraction', desc: 'Entity tagging & classification', icon: '🏷️' },
              { step: '09', label: 'Export & Audit', desc: 'TXT / JSON / PDF + log entry', icon: '📋' },
            ].map((item, i) => (
              <motion.div
                key={i}
                initial={{ opacity: 0, x: i % 2 === 0 ? -20 : 20 }}
                whileInView={{ opacity: 1, x: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.07 }}
                className="flex items-center gap-4 pipeline-step"
              >
                <span className="text-2xl w-8 text-center flex-shrink-0">{item.icon}</span>
                <div className="flex-shrink-0 w-8 h-8 rounded-lg flex items-center justify-center"
                  style={{ background: 'rgba(0,229,255,0.1)', border: '1px solid rgba(0,229,255,0.2)' }}>
                  <span className="text-xs font-mono text-sentinel-primary font-bold">{item.step}</span>
                </div>
                <div className="flex-1">
                  <span className="font-semibold text-sentinel-text text-sm">{item.label}</span>
                  <span className="text-sentinel-textMuted text-xs ml-2">— {item.desc}</span>
                </div>
                {i < 8 && (
                  <CheckCircle size={14} className="text-sentinel-accent flex-shrink-0" />
                )}
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ===== TECH STACK ===== */}
      <section className="py-16">
        <div className="max-w-5xl mx-auto px-6">
          <div className="text-center mb-10">
            <h2 className="text-2xl font-display font-bold text-white mb-2">Technology Stack</h2>
            <p className="text-sentinel-textMuted text-sm">Production-grade AI models and frameworks</p>
          </div>
          <div className="flex flex-wrap justify-center gap-3">
            {['React', 'Vite', 'TypeScript', 'TailwindCSS', 'FastAPI', 'SQLite', 
              'PaddleOCR', 'OpenCV', 'PyMuPDF', 'FastText', 'IndicTrans2', 'NLLB-200', 'Gemma 2B', 'Python'].map((tech, i) => (
              <motion.span
                key={tech}
                initial={{ opacity: 0, scale: 0.8 }}
                whileInView={{ opacity: 1, scale: 1 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.05 }}
                whileHover={{ scale: 1.08, y: -2 }}
                className="badge-primary cursor-default font-mono"
                style={{ fontSize: 12 }}
              >
                {tech}
              </motion.span>
            ))}
          </div>
        </div>
      </section>

      {/* ===== CTA FOOTER ===== */}
      <section className="py-20 text-center">
        <div className="max-w-2xl mx-auto px-6">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="glass-card p-10"
          >
            <div className="w-16 h-16 rounded-2xl mx-auto mb-6 flex items-center justify-center"
              style={{ background: 'rgba(0,229,255,0.1)', border: '1px solid rgba(0,229,255,0.3)' }}>
              <Shield size={32} className="text-sentinel-primary" />
            </div>
            <h2 className="text-3xl font-display font-bold text-white mb-3">
              Ready to Deploy
            </h2>
            <p className="text-sentinel-textMuted mb-8 leading-relaxed">
              Launch the full intelligence translation platform and experience mission-grade document processing.
            </p>
            <motion.button
              whileHover={{ scale: 1.04, boxShadow: '0 15px 50px rgba(0,229,255,0.4)' }}
              whileTap={{ scale: 0.98 }}
              onClick={() => navigate('/dashboard')}
              className="btn-primary inline-flex items-center gap-3 px-10 py-4 text-base"
            >
              <Zap size={20} />
              Launch Platform
              <ArrowRight size={18} />
            </motion.button>
          </motion.div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-6 border-t border-sentinel-border text-center">
        <p className="text-xs font-mono text-sentinel-textMuted">
          SentinelTranslate AI • Smart India Hackathon 2026 • All processing offline & encrypted
        </p>
      </footer>
    </div>
  );
};

export default LandingPage;
