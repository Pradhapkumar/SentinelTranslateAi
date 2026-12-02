import React from 'react';
import { motion } from 'framer-motion';
import { BookOpen, Search, RefreshCw, Database } from 'lucide-react';
import { mockKnowledgeBase } from '../../data/mockData';

const KnowledgeBase: React.FC = () => (
  <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="space-y-5">
    <div className="flex items-center justify-between">
      <div>
        <h1 className="text-2xl font-display font-bold text-sentinel-text">Knowledge Base</h1>
        <p className="text-sm text-sentinel-textMuted mt-0.5">Offline translation memory and domain glossaries</p>
      </div>
      <button className="btn-ghost flex items-center gap-2 text-sm">
        <RefreshCw size={14} /> Sync
      </button>
    </div>

    <div className="glass-card p-4 flex items-center gap-3">
      <Search size={16} className="text-sentinel-textMuted" />
      <input type="text" placeholder="Search knowledge base..." className="bg-transparent text-sm text-sentinel-text placeholder-sentinel-textMuted outline-none flex-1" />
    </div>

    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      {mockKnowledgeBase.map((kb, i) => (
        <motion.div
          key={kb.id}
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: i * 0.08 }}
          whileHover={{ y: -3, scale: 1.02 }}
          className="glass-card p-5 cursor-pointer"
        >
          <div className="flex items-start justify-between mb-3">
            <div className="w-10 h-10 rounded-xl flex items-center justify-center"
              style={{ background: 'rgba(0,229,255,0.1)', border: '1px solid rgba(0,229,255,0.2)' }}>
              <BookOpen size={18} className="text-sentinel-primary" />
            </div>
            <span className="badge-primary text-xs">{kb.category}</span>
          </div>
          <h3 className="font-semibold text-sentinel-text text-sm mb-3">{kb.title}</h3>
          <div className="space-y-1.5 text-xs font-mono text-sentinel-textMuted">
            <div className="flex justify-between">
              <span>Entries:</span>
              <span className="text-sentinel-primary">{kb.entries.toLocaleString()}</span>
            </div>
            <div className="flex justify-between">
              <span>Size:</span>
              <span className="text-sentinel-textMuted">{kb.size}</span>
            </div>
            <div className="flex justify-between">
              <span>Updated:</span>
              <span className="text-sentinel-textMuted">{kb.lastUpdated}</span>
            </div>
          </div>
          <div className="progress-bar mt-3">
            <div className="progress-fill" style={{ width: `${(kb.entries / 10000) * 100}%` }} />
          </div>
        </motion.div>
      ))}

      {/* Add new DB card */}
      <motion.div
        whileHover={{ y: -3, scale: 1.02 }}
        className="glass-card p-5 flex flex-col items-center justify-center text-center cursor-pointer"
        style={{ border: '2px dashed rgba(0,229,255,0.2)', minHeight: 180 }}
      >
        <Database size={28} className="text-sentinel-primary/40 mb-2" />
        <p className="text-sm text-sentinel-textMuted">Add Knowledge Base</p>
        <p className="text-xs text-sentinel-textMuted opacity-60 mt-1">Import domain glossary or terminology</p>
      </motion.div>
    </div>
  </motion.div>
);

export default KnowledgeBase;
