import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { Cpu, HardDrive, MemoryStick, Activity, CheckCircle, XCircle, AlertTriangle } from 'lucide-react';
import { mockSystemHealth } from '../../data/mockData';
import CircularProgress from '../../components/ui/CircularProgress';

const SystemHealth: React.FC = () => {
  const [metrics, setMetrics] = useState({
    cpu: mockSystemHealth.cpu,
    ram: mockSystemHealth.ram,
    disk: mockSystemHealth.storage,
    gpu: mockSystemHealth.gpu,
  });

  // Simulate live metrics
  useEffect(() => {
    const id = setInterval(() => {
      setMetrics(prev => ({
        cpu: Math.max(5, Math.min(95, prev.cpu + (Math.random() - 0.5) * 10)),
        ram: Math.max(20, Math.min(90, prev.ram + (Math.random() - 0.5) * 5)),
        disk: prev.disk,
        gpu: Math.max(5, Math.min(80, prev.gpu + (Math.random() - 0.5) * 8)),
      }));
    }, 2000);
    return () => clearInterval(id);
  }, []);

  const services = [
    { name: 'FastAPI Backend', status: 'online', port: '8000', latency: '12ms' },
    { name: 'SQLite Database', status: 'online', port: 'local', latency: '1ms' },
    { name: 'PaddleOCR Engine', status: 'online', port: 'local', latency: '—' },
    { name: 'IndicTrans2 Model', status: 'online', port: 'local', latency: '—' },
    { name: 'NLLB-200 Model', status: 'online', port: 'local', latency: '—' },
    { name: 'FastText LID', status: 'online', port: 'local', latency: '—' },
    { name: 'Gemma 2B', status: 'online', port: 'local', latency: '—' },
    { name: 'Knowledge Base', status: 'online', port: 'local', latency: '—' },
    { name: 'Cloud Services', status: 'disabled', port: '—', latency: '—' },
    { name: 'Network Egress', status: 'blocked', port: '—', latency: '—' },
  ];

  const getColor = (v: number) => v > 80 ? '#FF5252' : v > 60 ? '#FFC107' : '#00E5FF';

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-5"
    >
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-display font-bold text-sentinel-text">System Health</h1>
          <p className="text-sm text-sentinel-textMuted mt-0.5">
            Real-time system metrics and service status monitoring
          </p>
        </div>
        <div className="flex items-center gap-2 px-3 py-2 rounded-xl"
          style={{ background: 'rgba(76,175,80,0.1)', border: '1px solid rgba(76,175,80,0.2)' }}>
          <span className="status-online" />
          <span className="text-xs font-mono text-sentinel-accent font-bold">ALL SYSTEMS OPERATIONAL</span>
        </div>
      </div>

      {/* Circular gauges */}
      <div className="glass-card p-6">
        <h2 className="text-sm font-semibold text-sentinel-text mb-6">Hardware Metrics (Live)</h2>
        <div className="flex flex-wrap justify-around gap-6">
          {[
            { label: 'CPU Usage', value: Math.round(metrics.cpu), icon: Cpu, color: getColor(metrics.cpu) },
            { label: 'RAM Usage', value: Math.round(metrics.ram), icon: MemoryStick, color: getColor(metrics.ram) },
            { label: 'Disk Usage', value: Math.round(metrics.disk), icon: HardDrive, color: '#4CAF50' },
            { label: 'GPU Usage', value: Math.round(metrics.gpu), icon: Activity, color: getColor(metrics.gpu) },
          ].map((m, i) => (
            <div key={i} className="flex flex-col items-center gap-3">
              <CircularProgress
                value={m.value}
                size={120}
                strokeWidth={9}
                color={m.color}
                label={m.label}
              />
              <div className="flex items-center gap-1">
                <m.icon size={13} style={{ color: m.color }} />
                <span className="text-xs text-sentinel-textMuted">{m.label}</span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Services table */}
      <div className="glass-card p-5">
        <h2 className="text-sm font-semibold text-sentinel-text mb-4">Service Status</h2>
        <div className="space-y-2">
          {services.map((svc, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, x: -10 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: i * 0.04 }}
              className="flex items-center gap-4 p-3 rounded-xl"
              style={{ background: 'rgba(255,255,255,0.02)', border: '1px solid rgba(255,255,255,0.04)' }}
            >
              <div className="flex-shrink-0">
                {svc.status === 'online' ? (
                  <CheckCircle size={15} className="text-sentinel-accent" />
                ) : svc.status === 'blocked' ? (
                  <XCircle size={15} className="text-sentinel-critical" />
                ) : (
                  <AlertTriangle size={15} className="text-sentinel-warning" />
                )}
              </div>
              <div className="flex-1">
                <p className="text-sm font-medium text-sentinel-text">{svc.name}</p>
              </div>
              <span className="text-xs font-mono text-sentinel-textMuted">Port: {svc.port}</span>
              <span className="text-xs font-mono text-sentinel-textMuted">Latency: {svc.latency}</span>
              <span className={`badge text-xs ${
                svc.status === 'online' ? 'badge-accent' :
                svc.status === 'blocked' ? 'badge-critical' : 'badge-warning'
              }`}>
                {svc.status.toUpperCase()}
              </span>
            </motion.div>
          ))}
        </div>
      </div>

      {/* Memory breakdown */}
      <div className="grid grid-cols-2 gap-4">
        <div className="glass-card p-5 space-y-3">
          <h3 className="text-sm font-semibold text-sentinel-text">Memory Allocation</h3>
          {[
            { label: 'IndicTrans2 Model', value: 2.4, max: 8, unit: 'GB', color: '#00E5FF' },
            { label: 'NLLB-200 Model', value: 1.8, max: 8, unit: 'GB', color: '#4CAF50' },
            { label: 'Gemma 2B Model', value: 2.0, max: 8, unit: 'GB', color: '#FFC107' },
            { label: 'System + App', value: 1.0, max: 8, unit: 'GB', color: '#CE93D8' },
          ].map((m, i) => (
            <div key={i} className="space-y-1">
              <div className="flex justify-between text-xs">
                <span className="text-sentinel-textMuted">{m.label}</span>
                <span className="font-mono" style={{ color: m.color }}>{m.value} {m.unit}</span>
              </div>
              <div className="progress-bar">
                <div className="progress-fill" style={{ background: m.color, width: `${(m.value / m.max) * 100}%` }} />
              </div>
            </div>
          ))}
        </div>
        <div className="glass-card p-5 space-y-3">
          <h3 className="text-sm font-semibold text-sentinel-text">Storage Breakdown</h3>
          {[
            { label: 'AI Models', value: '6.2 GB', pct: 58, color: '#00E5FF' },
            { label: 'Knowledge Base', value: '1.8 GB', pct: 17, color: '#4CAF50' },
            { label: 'Documents (DB)', value: '0.9 GB', pct: 9, color: '#FFC107' },
            { label: 'System', value: '1.7 GB', pct: 16, color: '#CE93D8' },
          ].map((m, i) => (
            <div key={i} className="space-y-1">
              <div className="flex justify-between text-xs">
                <span className="text-sentinel-textMuted">{m.label}</span>
                <span className="font-mono" style={{ color: m.color }}>{m.value}</span>
              </div>
              <div className="progress-bar">
                <div className="progress-fill" style={{ background: m.color, width: `${m.pct}%` }} />
              </div>
            </div>
          ))}
        </div>
      </div>
    </motion.div>
  );
};

export default SystemHealth;
