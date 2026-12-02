import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { Shield, Globe, CheckCircle, Loader2 } from 'lucide-react';

interface LoadingScreenProps {
  onComplete: () => void;
}

const bootSteps = [
  { id: 1, text: 'BIOS POST Check...', delay: 0, duration: 400 },
  { id: 2, text: 'Initializing OCR Engine (PaddleOCR v2.7)...', delay: 400, duration: 600 },
  { id: 3, text: 'Loading AI Translation Model (IndicTrans2)...', delay: 1000, duration: 700 },
  { id: 4, text: 'Loading Secondary Model (NLLB-200)...', delay: 1700, duration: 500 },
  { id: 5, text: 'Initializing Language Detection (FastText LID)...', delay: 2200, duration: 400 },
  { id: 6, text: 'Loading Security & Encryption Layer...', delay: 2600, duration: 500 },
  { id: 7, text: 'Mounting Offline Knowledge Base (4.2 GB)...', delay: 3100, duration: 600 },
  { id: 8, text: 'Loading SQLite Document Store...', delay: 3700, duration: 300 },
  { id: 9, text: 'Starting FastAPI Backend (localhost:8000)...', delay: 4000, duration: 400 },
  { id: 10, text: 'Initializing NER Engine...', delay: 4400, duration: 400 },
  { id: 11, text: 'Running Security Audit...', delay: 4800, duration: 400 },
  { id: 12, text: 'Verifying Offline Status...', delay: 5200, duration: 300 },
  { id: 13, text: 'ALL SYSTEMS READY ✓', delay: 5500, duration: 0, success: true },
];

const LoadingScreen: React.FC<LoadingScreenProps> = ({ onComplete }) => {
  const [completedSteps, setCompletedSteps] = useState<number[]>([]);
  const [progress, setProgress] = useState(0);
  const [done, setDone] = useState(false);

  useEffect(() => {
    bootSteps.forEach((step) => {
      setTimeout(() => {
        setCompletedSteps(prev => [...prev, step.id]);
        setProgress(Math.round((step.id / bootSteps.length) * 100));
        if (step.id === bootSteps.length) {
          setDone(true);
          setTimeout(onComplete, 1000);
        }
      }, step.delay + step.duration);
    });
  }, [onComplete]);

  return (
    <div className="fixed inset-0 flex flex-col items-center justify-center z-50 overflow-hidden"
      style={{ background: '#030810' }}>
      
      {/* Grid background */}
      <div className="absolute inset-0 grid-bg" style={{ opacity: 0.5 }} />

      {/* Scan line */}
      <div className="scan-line absolute" style={{ zIndex: 1 }} />

      {/* Flicker overlay */}
      <div className="absolute inset-0 pointer-events-none"
        style={{ background: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.02) 0px, rgba(0,0,0,0.02) 1px, transparent 1px, transparent 2px)' }} />

      <div className="relative z-10 w-full max-w-2xl px-8">
        {/* Logo */}
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="flex items-center gap-4 mb-8"
        >
          <div className="w-12 h-12 rounded-2xl flex items-center justify-center"
            style={{ background: 'rgba(0,229,255,0.1)', border: '1px solid rgba(0,229,255,0.3)' }}>
            <Globe size={24} className="text-sentinel-primary" />
          </div>
          <div>
            <p className="font-display font-bold text-xl tracking-widest text-sentinel-primary">
              SENTINELTRANSLATE AI
            </p>
            <p className="text-xs font-mono text-sentinel-textMuted tracking-wider">
              SECURE OFFLINE INTELLIGENCE TRANSLATION PLATFORM
            </p>
          </div>
        </motion.div>

        {/* Boot terminal */}
        <div
          className="rounded-xl p-6 mb-6 font-mono"
          style={{
            background: 'rgba(0,0,0,0.6)',
            border: '1px solid rgba(0,229,255,0.15)',
            minHeight: 280,
          }}
        >
          <div className="flex items-center gap-2 mb-4 pb-3 border-b border-sentinel-border">
            <div className="w-3 h-3 rounded-full bg-critical-500" style={{ background: '#FF5252' }} />
            <div className="w-3 h-3 rounded-full" style={{ background: '#FFC107' }} />
            <div className="w-3 h-3 rounded-full" style={{ background: '#4CAF50' }} />
            <span className="ml-3 text-xs text-sentinel-textMuted">SENTINEL_BOOT_SEQUENCE v1.0</span>
          </div>

          <div className="space-y-1.5">
            {bootSteps.map((step) => {
              const isCompleted = completedSteps.includes(step.id);
              const isCurrent = !isCompleted && completedSteps.includes(step.id - 1) || (step.id === 1 && completedSteps.length === 0);
              
              if (!isCompleted && !isCurrent) return null;
              
              return (
                <motion.div
                  key={step.id}
                  initial={{ opacity: 0, x: -10 }}
                  animate={{ opacity: 1, x: 0 }}
                  className="flex items-center gap-3"
                >
                  {isCompleted ? (
                    step.success ? (
                      <CheckCircle size={13} style={{ color: '#4CAF50', flexShrink: 0 }} />
                    ) : (
                      <CheckCircle size={13} style={{ color: '#4CAF50', flexShrink: 0 }} />
                    )
                  ) : (
                    <Loader2 size={13} style={{ color: '#00E5FF', flexShrink: 0, animation: 'spin 1s linear infinite' }} />
                  )}
                  <span
                    className="text-xs"
                    style={{ color: step.success ? '#4CAF50' : isCompleted ? '#7A8BA8' : '#00E5FF' }}
                  >
                    {step.text}
                  </span>
                  {isCompleted && !step.success && (
                    <span className="text-xs text-sentinel-accent ml-auto">[OK]</span>
                  )}
                </motion.div>
              );
            })}
          </div>
        </div>

        {/* Progress bar */}
        <div className="space-y-2">
          <div className="flex justify-between items-center">
            <span className="text-xs font-mono text-sentinel-textMuted">SYSTEM INITIALIZATION</span>
            <span className="text-xs font-mono text-sentinel-primary">{progress}%</span>
          </div>
          <div className="loading-bar">
            <motion.div
              className="loading-bar-fill"
              initial={{ width: 0 }}
              animate={{ width: `${progress}%` }}
              transition={{ duration: 0.3 }}
            />
          </div>
        </div>

        {/* Status indicators */}
        <div className="flex items-center gap-6 mt-4">
          <div className="flex items-center gap-2">
            <Shield size={12} className="text-sentinel-accent" />
            <span className="text-xs font-mono text-sentinel-textMuted">ENCRYPTED</span>
          </div>
          <div className="flex items-center gap-2">
            <span className="status-online" />
            <span className="text-xs font-mono text-sentinel-textMuted">AIR-GAPPED</span>
          </div>
          <div className="flex items-center gap-2">
            <span className="text-xs font-mono text-sentinel-textMuted">NO CLOUD DEPENDENCY</span>
          </div>
        </div>

        {done && (
          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            className="text-center mt-6"
          >
            <p className="font-mono text-sentinel-accent font-bold tracking-widest text-sm">
              ▶ MISSION READY — LAUNCHING PLATFORM
            </p>
          </motion.div>
        )}
      </div>
    </div>
  );
};

export default LoadingScreen;
