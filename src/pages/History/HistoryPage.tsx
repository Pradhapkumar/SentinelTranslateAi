import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { CheckCircle, AlertTriangle, Search, FileText, Image, Type } from 'lucide-react';
import { mockTranslationHistory } from '../../data/mockData';
import { formatDate } from '../../utils/cn';

const typeIcon = { image: Image, pdf: FileText, text: Type };

const HistoryPage: React.FC = () => {
  const [filter, setFilter] = useState('all');
  const [search, setSearch] = useState('');

  const filtered = mockTranslationHistory.filter(h => {
    if (filter !== 'all' && h.type !== filter) return false;
    if (search && !h.sourceLanguage.toLowerCase().includes(search.toLowerCase()) &&
        !h.docClass.toLowerCase().includes(search.toLowerCase())) return false;
    return true;
  });

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-5"
    >
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-display font-bold text-sentinel-text">Translation History</h1>
          <p className="text-sm text-sentinel-textMuted mt-0.5">Complete record of all processed documents</p>
        </div>
        <span className="badge-primary">{mockTranslationHistory.length} total</span>
      </div>

      {/* Filters */}
      <div className="glass-card p-4 flex flex-wrap items-center gap-3">
        <div className="flex items-center gap-2 flex-1 min-w-48">
          <Search size={14} className="text-sentinel-textMuted" />
          <input
            value={search}
            onChange={e => setSearch(e.target.value)}
            placeholder="Search by language or document type..."
            className="bg-transparent text-sm text-sentinel-text placeholder-sentinel-textMuted outline-none flex-1"
          />
        </div>
        <div className="flex gap-2">
          {['all', 'image', 'pdf', 'text'].map(f => (
            <button
              key={f}
              onClick={() => setFilter(f)}
              className={`text-xs px-3 py-1.5 rounded-lg transition-all capitalize ${
                filter === f
                  ? 'bg-sentinel-primary text-sentinel-bg font-bold'
                  : 'text-sentinel-textMuted hover:text-sentinel-text'
              }`}
              style={filter === f ? {} : { border: '1px solid rgba(255,255,255,0.06)' }}
            >
              {f}
            </button>
          ))}
        </div>
      </div>

      {/* Table */}
      <div className="glass-card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr style={{ borderBottom: '1px solid rgba(0,229,255,0.08)' }}>
                {['Status', 'Type', 'Language', 'Document Class', 'OCR', 'Translation', 'Latency', 'User', 'Time'].map(h => (
                  <th key={h} className="px-4 py-3 text-left text-xs font-semibold text-sentinel-textMuted">
                    {h}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {filtered.map((item, i) => {
                const TypeIcon = typeIcon[item.type as keyof typeof typeIcon] || FileText;
                return (
                  <motion.tr
                    key={item.id}
                    initial={{ opacity: 0, x: -10 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: i * 0.05 }}
                    className="group hover:bg-white/3 transition-colors cursor-pointer"
                    style={{ borderBottom: '1px solid rgba(255,255,255,0.03)' }}
                  >
                    <td className="px-4 py-3">
                      {item.status === 'completed' ? (
                        <CheckCircle size={14} className="text-sentinel-accent" />
                      ) : (
                        <AlertTriangle size={14} className="text-sentinel-critical" />
                      )}
                    </td>
                    <td className="px-4 py-3">
                      <div className="flex items-center gap-1.5">
                        <TypeIcon size={13} className="text-sentinel-textMuted" />
                        <span className="text-xs capitalize text-sentinel-textMuted">{item.type}</span>
                      </div>
                    </td>
                    <td className="px-4 py-3">
                      <span className="text-xs text-sentinel-text">{item.sourceLanguage} → EN</span>
                    </td>
                    <td className="px-4 py-3">
                      <span className="badge-primary text-xs">{item.docClass}</span>
                    </td>
                    <td className="px-4 py-3">
                      <span className="text-xs font-mono" style={{
                        color: item.ocrAccuracy > 90 ? '#4CAF50' : item.ocrAccuracy > 70 ? '#FFC107' : '#FF5252'
                      }}>
                        {item.ocrAccuracy.toFixed(1)}%
                      </span>
                    </td>
                    <td className="px-4 py-3">
                      <span className="text-xs font-mono text-sentinel-textMuted">
                        {item.translationQuality > 0 ? `${item.translationQuality.toFixed(1)}%` : '—'}
                      </span>
                    </td>
                    <td className="px-4 py-3">
                      <span className="text-xs font-mono text-sentinel-textMuted">{item.latency}ms</span>
                    </td>
                    <td className="px-4 py-3">
                      <span className="text-xs font-mono text-sentinel-primary">{item.user}</span>
                    </td>
                    <td className="px-4 py-3">
                      <span className="text-xs text-sentinel-textMuted">{formatDate(item.timestamp)}</span>
                    </td>
                  </motion.tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </motion.div>
  );
};

export default HistoryPage;
