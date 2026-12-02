import React, { useState, useRef, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Upload, X, CheckCircle,
  FileImage, Loader2, Zap, AlertCircle, BookOpen
} from 'lucide-react';
import { uploadDocument, translateJob } from '../../utils/api';
import type { FullPipelineResponse } from '../../utils/api';

const UploadCenter: React.FC = () => {
  const [dragging, setDragging] = useState(false);
  const [file, setFile] = useState<File | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [processing, setProcessing] = useState(false);
  const [pipelineResult, setPipelineResult] = useState<FullPipelineResponse | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const fileRef = useRef<HTMLInputElement>(null);

  const handleFile = useCallback((f: File) => {
    if (!f.type.startsWith('image/')) return;
    setFile(f);
    const url = URL.createObjectURL(f);
    setPreview(url);
    setPipelineResult(null);
    setErrorMsg(null);
  }, []);

  const handleDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setDragging(false);
    const f = e.dataTransfer.files[0];
    if (f) handleFile(f);
  }, [handleFile]);

  const handleProcess = async () => {
    if (!file) return;
    setProcessing(true);
    setErrorMsg(null);

    try {
      // 1. Upload image to backend
      const uploadResp = await uploadDocument(file);
      // 2. Run translation pipeline
      const result = await translateJob(uploadResp.job_id);
      setPipelineResult(result);
    } catch (err: any) {
      console.error('Image OCR error:', err);
      setErrorMsg(err.message || 'Image OCR processing failed');
    } finally {
      setProcessing(false);
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-6 max-w-4xl mx-auto"
    >
      <div>
        <h1 className="text-2xl font-display font-bold text-sentinel-text">Translate Image</h1>
        <p className="text-sm text-sentinel-textMuted mt-0.5">
          Upload an image for PaddleOCR extraction, Nepali/Sinhala language detection, and AI translation
        </p>
      </div>

      {errorMsg && (
        <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-red-300 text-xs flex items-center gap-2">
          <AlertCircle size={16} />
          <span>{errorMsg}</span>
        </div>
      )}

      {/* Upload zone */}
      {!preview ? (
        <motion.div
          className={`drop-zone relative flex flex-col items-center justify-center p-16 text-center cursor-pointer ${dragging ? 'dragging' : ''}`}
          style={{ minHeight: 320 }}
          onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
          onDragLeave={() => setDragging(false)}
          onDrop={handleDrop}
          onClick={() => fileRef.current?.click()}
          whileHover={{ scale: 1.01 }}
        >
          <input
            ref={fileRef}
            type="file"
            accept="image/*"
            className="hidden"
            onChange={(e) => e.target.files?.[0] && handleFile(e.target.files[0])}
          />
          
          <motion.div
            animate={{ y: dragging ? -10 : [0, -6, 0] }}
            transition={{ repeat: dragging ? 0 : Infinity, duration: 2, ease: 'easeInOut' }}
            className="w-20 h-20 rounded-2xl flex items-center justify-center mb-6"
            style={{ background: 'rgba(0,229,255,0.08)', border: '2px dashed rgba(0,229,255,0.4)' }}
          >
            <Upload size={32} className="text-sentinel-primary" />
          </motion.div>

          <h3 className="text-lg font-bold text-sentinel-text mb-2">
            {dragging ? 'Drop to upload' : 'Drag & Drop Image'}
          </h3>
          <p className="text-sm text-sentinel-textMuted mb-4">
            Supports Nepali & Sinhala scanned notices, inscriptions, images
          </p>
          <div className="flex flex-wrap justify-center gap-2">
            {['JPG', 'PNG', 'WEBP', 'BMP'].map(ext => (
              <span key={ext} className="badge-primary text-xs">{ext}</span>
            ))}
          </div>

          {dragging && <div className="scan-line" />}
        </motion.div>
      ) : null}

      {/* Preview & Processing */}
      <AnimatePresence>
        {preview && (
          <motion.div
            initial={{ opacity: 0, scale: 0.98 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.98 }}
            className="glass-card p-5 space-y-5"
          >
            <div className="flex items-start gap-5">
              {/* Image preview */}
              <div className="flex-1 relative rounded-xl overflow-hidden"
                style={{ border: '1px solid rgba(0,229,255,0.15)', minHeight: 220, background: '#0a0f1e' }}>
                <img src={preview} alt="Preview" className="w-full h-full object-contain" style={{ maxHeight: 320 }} />
                
                {processing && (
                  <div className="absolute inset-0 flex flex-col items-center justify-center gap-3 bg-black/80">
                    <div className="scan-line" />
                    <Loader2 size={32} className="text-sentinel-primary animate-spin" />
                    <p className="text-sm font-mono text-sentinel-primary">Running PaddleOCR & FastText...</p>
                  </div>
                )}
              </div>

              {/* Controls */}
              <div className="flex-shrink-0 w-64 space-y-4">
                <div className="flex items-center gap-2">
                  <FileImage size={16} className="text-sentinel-primary" />
                  <span className="text-sm font-semibold text-sentinel-text truncate">
                    {file?.name || 'image.jpg'}
                  </span>
                </div>

                <div className="space-y-2 text-xs font-mono text-sentinel-textMuted">
                  <div className="flex justify-between">
                    <span>Size:</span>
                    <span>{file ? (file.size / 1024).toFixed(0) + ' KB' : '—'}</span>
                  </div>
                  <div className="flex justify-between">
                    <span>OCR:</span>
                    <span className="text-sentinel-accent">PaddleOCR</span>
                  </div>
                  <div className="flex justify-between">
                    <span>Language:</span>
                    <span className="text-cyan-400">FastText LID</span>
                  </div>
                </div>

                <button
                  onClick={handleProcess}
                  disabled={processing || !!pipelineResult}
                  className="w-full btn-primary flex items-center justify-center gap-2"
                >
                  {processing ? (
                    <><Loader2 size={16} className="animate-spin" /> OCR Processing...</>
                  ) : pipelineResult ? (
                    <><CheckCircle size={16} /> Complete</>
                  ) : (
                    <><Zap size={16} /> Run OCR + Translate</>
                  )}
                </button>

                <button
                  onClick={() => { setFile(null); setPreview(null); setPipelineResult(null); }}
                  className="w-full flex items-center justify-center gap-2 text-xs text-sentinel-textMuted hover:text-sentinel-critical transition-colors"
                >
                  <X size={14} />
                  Remove Image
                </button>
              </div>
            </div>

            {/* Translation Output */}
            {pipelineResult && (
              <div className="pt-4 border-t border-white/10 space-y-4">
                <div className="glass-card p-4 space-y-2">
                  <div className="flex items-center justify-between">
                    <h3 className="text-xs font-semibold text-sentinel-textMuted uppercase tracking-wider">
                      OCR Extracted & Translated Output ({pipelineResult.source_language})
                    </h3>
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
          </motion.div>
        )}
      </AnimatePresence>
    </motion.div>
  );
};

export default UploadCenter;
