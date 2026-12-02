import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FileText, X, Zap, Layers, AlertCircle, BookOpen } from 'lucide-react';
import { uploadDocument, translateJob } from '../../utils/api';
import type { FullPipelineResponse } from '../../utils/api';

const TranslatePDF: React.FC = () => {
  const [file, setFile] = useState<File | null>(null);
  const [processing, setProcessing] = useState(false);
  const [progress, setProgress] = useState(0);
  const [pipelineResult, setPipelineResult] = useState<FullPipelineResponse | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const handleFile = (f: File) => {
    if (f.type !== 'application/pdf' && !f.name.endsWith('.pdf')) return;
    setFile(f);
    setPipelineResult(null);
    setErrorMsg(null);
    setProgress(0);
  };

  const handleProcess = async () => {
    if (!file) return;
    setProcessing(true);
    setErrorMsg(null);
    setProgress(15);

    try {
      // 1. Upload document
      const uploadResp = await uploadDocument(file);
      setProgress(50);

      // 2. Translate job
      const result = await translateJob(uploadResp.job_id);
      setProgress(100);
      setPipelineResult(result);
    } catch (err: any) {
      console.error('PDF Processing Error:', err);
      setErrorMsg(err.message || 'PDF processing failed');
    } finally {
      setProcessing(false);
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-5 max-w-3xl mx-auto"
    >
      <div>
        <h1 className="text-2xl font-display font-bold text-sentinel-text">Translate PDF</h1>
        <p className="text-sm text-sentinel-textMuted mt-0.5">
          Upload a PDF document for multi-page OCR, FastText language detection, and AI translation
        </p>
      </div>

      {errorMsg && (
        <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-red-300 text-xs flex items-center gap-2">
          <AlertCircle size={16} />
          <span>{errorMsg}</span>
        </div>
      )}

      {!file ? (
        <div
          className="drop-zone flex flex-col items-center justify-center p-16 text-center cursor-pointer"
          style={{ minHeight: 280 }}
          onClick={() => document.getElementById('pdf-input')?.click()}
          onDragOver={(e) => e.preventDefault()}
          onDrop={(e) => {
            e.preventDefault();
            const f = e.dataTransfer.files[0];
            if (f) handleFile(f);
          }}
        >
          <input
            id="pdf-input"
            type="file"
            accept="application/pdf"
            className="hidden"
            onChange={(e) => e.target.files?.[0] && handleFile(e.target.files[0])}
          />
          <motion.div
            animate={{ y: [0, -6, 0] }}
            transition={{ repeat: Infinity, duration: 2 }}
            className="w-20 h-20 rounded-2xl flex items-center justify-center mb-5"
            style={{ background: 'rgba(0,229,255,0.08)', border: '2px dashed rgba(0,229,255,0.4)' }}
          >
            <FileText size={32} className="text-sentinel-primary" />
          </motion.div>
          <h3 className="text-lg font-bold text-sentinel-text mb-2">Drop PDF Here</h3>
          <p className="text-sm text-sentinel-textMuted">Supports Nepali & Sinhala scanned or searchable PDFs</p>
          <div className="flex gap-2 mt-4">
            <span className="badge-primary">Nepali PDF</span>
            <span className="badge-primary">Sinhala PDF</span>
            <span className="badge-primary">Multi-Page Chunking</span>
          </div>
        </div>
      ) : (
        <div className="glass-card p-6 space-y-5">
          <div className="flex items-start gap-4">
            <div className="w-14 h-16 rounded-xl flex items-center justify-center flex-shrink-0"
              style={{ background: 'rgba(255,82,82,0.1)', border: '1px solid rgba(255,82,82,0.2)' }}>
              <FileText size={24} style={{ color: '#FF5252' }} />
            </div>
            <div className="flex-1">
              <p className="font-semibold text-sentinel-text">{file.name}</p>
              <div className="flex gap-4 mt-1 text-xs font-mono text-sentinel-textMuted">
                <span>{(file.size / 1024 / 1024).toFixed(2)} MB</span>
                <span>PDF Document</span>
                <span className="text-sentinel-accent">Ready for pipeline</span>
              </div>
            </div>
            <button onClick={() => { setFile(null); setPipelineResult(null); }} className="text-sentinel-textMuted hover:text-sentinel-critical transition-colors">
              <X size={16} />
            </button>
          </div>

          {/* PDF processing options */}
          <div className="grid grid-cols-2 gap-3">
            {[
              { label: 'Pipeline Mode', value: 'Searchable / PaddleOCR' },
              { label: 'Language Detection', value: 'FastText + Unicode' },
              { label: 'Chunk Size', value: '500-800 Words' },
              { label: 'Translation Model', value: 'IndicTrans2 / NLLB' },
            ].map((opt, i) => (
              <div key={i} className="flex justify-between px-3 py-2 rounded-lg"
                style={{ background: 'rgba(255,255,255,0.03)' }}>
                <span className="text-xs text-sentinel-textMuted">{opt.label}:</span>
                <span className="text-xs font-mono text-sentinel-primary">{opt.value}</span>
              </div>
            ))}
          </div>

          {/* Progress */}
          {(processing || pipelineResult) && (
            <div className="space-y-2">
              <div className="flex justify-between text-xs text-sentinel-textMuted">
                <span>{pipelineResult ? 'Pipeline Complete' : 'Processing Document...'}</span>
                <span>{progress}%</span>
              </div>
              <div className="loading-bar">
                <motion.div
                  className="loading-bar-fill"
                  animate={{ width: `${progress}%` }}
                  transition={{ duration: 0.1 }}
                />
              </div>
              {pipelineResult && (
                <div className="flex flex-wrap gap-3 text-xs text-sentinel-textMuted pt-1">
                  <span className="text-sentinel-accent">✓ Detected {pipelineResult.source_language}</span>
                  <span className="text-sentinel-accent">✓ {pipelineResult.pages_processed} page(s)</span>
                  <span className="text-sentinel-accent">✓ {pipelineResult.words_processed} words</span>
                  <span className="text-sentinel-accent">✓ Trust Score: {(pipelineResult.trust_score * 100).toFixed(1)}%</span>
                </div>
              )}
            </div>
          )}

          <div className="flex gap-3">
            <button
              onClick={handleProcess}
              disabled={processing || !!pipelineResult}
              className="btn-primary flex items-center gap-2"
            >
              {processing ? (
                <><span className="animate-spin w-4 h-4 border-2 border-current border-t-transparent rounded-full" /> Processing PDF...</>
              ) : pipelineResult ? (
                <><Layers size={16} /> Completed</>
              ) : (
                <><Zap size={16} /> Process PDF</>
              )}
            </button>
          </div>

          {/* Live Translation Output */}
          {pipelineResult && (
            <div className="pt-4 border-t border-white/10 space-y-4">
              <div className="glass-card p-4 space-y-2">
                <div className="flex items-center justify-between">
                  <h3 className="text-xs font-semibold text-sentinel-textMuted uppercase tracking-wider">English Translation Output</h3>
                  <span className="text-xs px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 font-semibold">{pipelineResult.translation_model}</span>
                </div>
                {pipelineResult.status === 'unsupported_language' ? (
                  <div className="p-3 rounded-lg bg-amber-500/10 border border-amber-500/30 text-amber-200 text-xs">
                    <p className="font-bold">{pipelineResult.translated_text}</p>
                  </div>
                ) : (
                  <div className="p-3 rounded-lg bg-black/40 text-xs leading-relaxed font-sans text-emerald-100 whitespace-pre-wrap max-h-60 overflow-y-auto">
                    {pipelineResult.translated_text}
                  </div>
                )}
              </div>

              {/* Term explanations */}
              {pipelineResult.term_explanations && pipelineResult.term_explanations.length > 0 && (
                <div className="glass-card p-4 space-y-2">
                  <div className="flex items-center gap-2">
                    <BookOpen size={14} className="text-amber-400" />
                    <h3 className="text-xs font-semibold text-sentinel-text">Term Explanation Engine</h3>
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                    {pipelineResult.term_explanations.map((item, idx) => (
                      <div key={idx} className="p-2.5 rounded-lg border border-amber-500/20 bg-amber-500/5 text-xs space-y-0.5">
                        <div className="flex justify-between font-bold text-amber-300">
                          <span>{item.original}</span>
                          <span className="text-[10px] font-normal text-amber-200">{item.category}</span>
                        </div>
                        <p className="text-white">→ {item.translation}</p>
                        <p className="text-sentinel-textMuted text-[11px]">{item.meaning}</p>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          )}
        </div>
      )}
    </motion.div>
  );
};

export default TranslatePDF;
