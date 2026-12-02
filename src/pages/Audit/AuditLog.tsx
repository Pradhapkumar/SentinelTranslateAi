import React from 'react';
import { motion } from 'framer-motion';
import { Shield, CheckCircle, AlertTriangle, XCircle } from 'lucide-react';
import { mockAuditLog } from '../../data/mockData';
import { formatDate } from '../../utils/cn';

const statusIcon = {
  success: { icon: CheckCircle, color: '#4CAF50' },
  warning: { icon: AlertTriangle, color: '#FFC107' },
  error: { icon: XCircle, color: '#FF5252' },
};

const AuditLog: React.FC = () => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-5"
    >
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-display font-bold text-sentinel-text">Audit Log</h1>
          <p className="text-sm text-sentinel-textMuted mt-0.5">
            Privacy-safe operation timeline — No document content stored
          </p>
        </div>
        <div className="flex items-center gap-2 px-3 py-2 rounded-xl"
          style={{ background: 'rgba(76,175,80,0.08)', border: '1px solid rgba(76,175,80,0.2)' }}>
          <Shield size={14} className="text-sentinel-accent" />
          <span className="text-xs font-mono text-sentinel-accent">PRIVACY COMPLIANT</span>
        </div>
      </div>

      {/* Privacy notice */}
      <div className="glass-card p-4 flex gap-3"
        style={{ borderColor: 'rgba(0,229,255,0.2)', background: 'rgba(0,229,255,0.03)' }}>
        <Shield size={16} className="text-sentinel-primary flex-shrink-0 mt-0.5" />
        <p className="text-xs text-sentinel-textMuted">
          <span className="text-sentinel-primary font-semibold">Privacy-Safe Audit: </span>
          Only operation metadata is logged (time, status, latency, user, module). 
          No document content, OCR text, or translations are stored in the audit log.
          Full chain-of-custody tracking without data exposure.
        </p>
      </div>

      {/* Stats row */}
      <div className="grid grid-cols-3 gap-4">
        {[
          { label: 'Total Operations', value: mockAuditLog.length, color: '#00E5FF' },
          { label: 'Successful', value: mockAuditLog.filter(l => l.status === 'success').length, color: '#4CAF50' },
          { label: 'Warnings / Errors', value: mockAuditLog.filter(l => l.status !== 'success').length, color: '#FFC107' },
        ].map((s, i) => (
          <div key={i} className="glass-card p-4 text-center">
            <p className="text-2xl font-bold font-display" style={{ color: s.color }}>{s.value}</p>
            <p className="text-xs text-sentinel-textMuted mt-1">{s.label}</p>
          </div>
        ))}
      </div>

      {/* Timeline */}
      <div className="glass-card p-5">
        <h2 className="text-sm font-semibold text-sentinel-text mb-5">Operation Timeline</h2>
        <div>
          {mockAuditLog.map((log, i) => {
            const S = statusIcon[log.status as keyof typeof statusIcon] || statusIcon.success;
            return (
              <motion.div
                key={log.id}
                initial={{ opacity: 0, x: -15 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: i * 0.07 }}
                className="timeline-item"
              >
                <div className="timeline-dot" style={{ color: S.color, borderColor: S.color }}>
                  <S.icon size={8} style={{ color: S.color }} />
                </div>

                <div className="glass-card p-4 hover:border-sentinel-primary/20 transition-all duration-200">
                  <div className="flex flex-wrap items-start justify-between gap-2">
                    <div className="flex items-center gap-2">
                      <S.icon size={14} style={{ color: S.color }} />
                      <span className="text-sm font-semibold text-sentinel-text font-mono">
                        {log.action}
                      </span>
                    </div>
                    <span className={`badge ${
                      log.status === 'success' ? 'badge-accent' :
                      log.status === 'warning' ? 'badge-warning' : 'badge-critical'
                    } text-xs`}>
                      {log.status.toUpperCase()}
                    </span>
                  </div>

                  <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mt-3">
                    {[
                      { label: 'Time', value: formatDate(log.timestamp) },
                      { label: 'Module', value: log.module },
                      { label: 'User', value: log.user },
                      { label: 'Latency', value: `${log.latency}ms` },
                    ].map((field, fi) => (
                      <div key={fi}>
                        <p className="text-xs text-sentinel-textMuted">{field.label}</p>
                        <p className="text-xs font-mono text-sentinel-text mt-0.5">{field.value}</p>
                      </div>
                    ))}
                  </div>

                  <div className="mt-2 flex items-center gap-2">
                    <span className="text-xs font-mono text-sentinel-textMuted">Session:</span>
                    <span className="text-xs font-mono text-sentinel-primary">{log.sessionId}</span>
                    <span className="text-xs text-sentinel-textMuted ml-auto opacity-50">
                      [Content NOT logged — Privacy safe]
                    </span>
                  </div>
                </div>
              </motion.div>
            );
          })}
        </div>
      </div>
    </motion.div>
  );
};

export default AuditLog;
