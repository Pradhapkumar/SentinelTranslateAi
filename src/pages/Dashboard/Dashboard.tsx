import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import {
  FileText, Image, Languages, Cpu, HardDrive,
  MemoryStick, WifiOff, CheckCircle,
  AlertTriangle, Shield
} from 'lucide-react';
import { StatCard } from '../../components/ui/Card';
import CircularProgress from '../../components/ui/CircularProgress';
import { mockStats, mockSystemHealth, mockTranslationHistory, mockAnalyticsData } from '../../data/mockData';
import {
  AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  PieChart, Pie, Cell
} from 'recharts';

const COLORS_PIE = ['#00E5FF', '#4CAF50', '#FFC107', '#FF5252', '#CE93D8', '#64B5F6'];

const Dashboard: React.FC = () => {
  const [cpu, setCpu] = useState(mockSystemHealth.cpu);
  const [ram, setRam] = useState(mockSystemHealth.ram);

  // Simulate live metrics
  useEffect(() => {
    const id = setInterval(() => {
      setCpu(prev => Math.max(10, Math.min(90, prev + (Math.random() - 0.5) * 8)));
      setRam(prev => Math.max(20, Math.min(85, prev + (Math.random() - 0.5) * 4)));
    }, 3000);
    return () => clearInterval(id);
  }, []);

  const containerVariants = {
    hidden: { opacity: 0 },
    visible: { opacity: 1, transition: { staggerChildren: 0.08 } },
  };

  const itemVariants = {
    hidden: { opacity: 0, y: 16 },
    visible: { opacity: 1, y: 0 },
  };

  return (
    <motion.div
      variants={containerVariants}
      initial="hidden"
      animate="visible"
      className="space-y-6"
    >
      {/* Header */}
      <motion.div variants={itemVariants} className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-display font-bold text-sentinel-text">Mission Dashboard</h1>
          <p className="text-sm text-sentinel-textMuted mt-0.5">
            Real-time intelligence translation operations overview
          </p>
        </div>
        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2 px-3 py-2 rounded-xl"
            style={{ background: 'rgba(76,175,80,0.1)', border: '1px solid rgba(76,175,80,0.2)' }}>
            <WifiOff size={14} className="text-sentinel-accent" />
            <span className="text-xs font-mono text-sentinel-accent font-bold">OFFLINE • SECURE</span>
          </div>
          <div className="flex items-center gap-2 px-3 py-2 rounded-xl"
            style={{ background: 'rgba(0,229,255,0.08)', border: '1px solid rgba(0,229,255,0.15)' }}>
            <Shield size={14} className="text-sentinel-primary" />
            <span className="text-xs font-mono text-sentinel-primary">ENCRYPTED</span>
          </div>
        </div>
      </motion.div>

      {/* Stats Cards */}
      <motion.div variants={itemVariants} className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <StatCard
          title="Documents Today"
          value={mockStats.todayDocuments}
          change="+12%"
          icon={<FileText size={20} />}
          color="primary"
          subtitle="Total processed"
        />
        <StatCard
          title="Images Processed"
          value={mockStats.images}
          change="+8%"
          icon={<Image size={20} />}
          color="accent"
        />
        <StatCard
          title="PDFs Processed"
          value={mockStats.pdfs}
          change="+5%"
          icon={<FileText size={20} />}
          color="warning"
        />
        <StatCard
          title="Text Translations"
          value={mockStats.translations}
          change="+3%"
          icon={<Languages size={20} />}
          color="primary"
        />
      </motion.div>

      {/* Quality Metrics Row */}
      <motion.div variants={itemVariants} className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="glass-card p-5 flex items-center gap-4">
          <CircularProgress
            value={mockStats.ocrAccuracy}
            size={80}
            strokeWidth={6}
            color="#00E5FF"
          />
          <div>
            <p className="text-sm font-bold text-sentinel-text">OCR Accuracy</p>
            <p className="text-xs text-sentinel-textMuted">PaddleOCR Engine</p>
            <p className="text-xs text-sentinel-accent mt-1">↑ 0.3% from yesterday</p>
          </div>
        </div>
        <div className="glass-card p-5 flex items-center gap-4">
          <CircularProgress
            value={mockStats.translationAccuracy}
            size={80}
            strokeWidth={6}
            color="#4CAF50"
          />
          <div>
            <p className="text-sm font-bold text-sentinel-text">Translation Quality</p>
            <p className="text-xs text-sentinel-textMuted">IndicTrans2 + NLLB</p>
            <p className="text-xs text-sentinel-accent mt-1">↑ 1.1% from yesterday</p>
          </div>
        </div>
        <div className="glass-card p-5 flex items-center gap-4">
          <div className="flex-shrink-0 w-20 h-20 flex flex-col items-center justify-center rounded-full"
            style={{ border: '6px solid rgba(255,193,7,0.3)' }}>
            <span className="text-xl font-bold font-mono text-sentinel-warning">
              {mockStats.processingTime}s
            </span>
          </div>
          <div>
            <p className="text-sm font-bold text-sentinel-text">Avg. Processing Time</p>
            <p className="text-xs text-sentinel-textMuted">Per document</p>
            <p className="text-xs text-sentinel-warning mt-1">Target: &lt;3s</p>
          </div>
        </div>
      </motion.div>

      {/* Charts Row */}
      <motion.div variants={itemVariants} className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        {/* Area chart */}
        <div className="glass-card p-5 lg:col-span-2">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h3 className="text-sm font-semibold text-sentinel-text">Documents Processed (7 Days)</h3>
              <p className="text-xs text-sentinel-textMuted">Daily volume & accuracy trend</p>
            </div>
            <div className="badge-primary">LIVE</div>
          </div>
          <ResponsiveContainer width="100%" height={200}>
            <AreaChart data={mockAnalyticsData.daily}>
              <defs>
                <linearGradient id="docGrad" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#00E5FF" stopOpacity={0.3} />
                  <stop offset="95%" stopColor="#00E5FF" stopOpacity={0} />
                </linearGradient>
                <linearGradient id="accGrad" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#4CAF50" stopOpacity={0.3} />
                  <stop offset="95%" stopColor="#4CAF50" stopOpacity={0} />
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} />
              <Tooltip
                contentStyle={{
                  background: 'rgba(15,26,46,0.95)', border: '1px solid rgba(0,229,255,0.2)',
                  borderRadius: 10, fontSize: 12,
                }}
              />
              <Area type="monotone" dataKey="documents" stroke="#00E5FF" fill="url(#docGrad)" name="Docs" />
            </AreaChart>
          </ResponsiveContainer>
        </div>

        {/* Language pie */}
        <div className="glass-card p-5">
          <div className="mb-4">
            <h3 className="text-sm font-semibold text-sentinel-text">Languages Detected</h3>
            <p className="text-xs text-sentinel-textMuted">Source language distribution</p>
          </div>
          <ResponsiveContainer width="100%" height={180}>
            <PieChart>
              <Pie
                data={mockAnalyticsData.languages}
                cx="50%" cy="50%"
                innerRadius={45}
                outerRadius={75}
                paddingAngle={3}
                dataKey="value"
              >
                {mockAnalyticsData.languages.map((_, i) => (
                  <Cell key={i} fill={COLORS_PIE[i % COLORS_PIE.length]} />
                ))}
              </Pie>
              <Tooltip
                contentStyle={{
                  background: 'rgba(15,26,46,0.95)', border: '1px solid rgba(0,229,255,0.2)',
                  borderRadius: 10, fontSize: 12,
                }}
              />
            </PieChart>
          </ResponsiveContainer>
          <div className="grid grid-cols-2 gap-1 mt-2">
            {mockAnalyticsData.languages.map((l, i) => (
              <div key={i} className="flex items-center gap-1.5">
                <div className="w-2 h-2 rounded-full flex-shrink-0"
                  style={{ background: COLORS_PIE[i % COLORS_PIE.length] }} />
                <span className="text-xs text-sentinel-textMuted">{l.name}: {l.value}%</span>
              </div>
            ))}
          </div>
        </div>
      </motion.div>

      {/* System Health & Recent Activity */}
      <motion.div variants={itemVariants} className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        {/* System Health */}
        <div className="glass-card p-5">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-sm font-semibold text-sentinel-text">System Health</h3>
            <span className="badge-accent">ALL SYSTEMS GO</span>
          </div>
          
          <div className="space-y-3">
            {[
              { label: 'CPU Usage', value: cpu, color: cpu > 70 ? '#FF5252' : '#00E5FF', icon: <Cpu size={14} /> },
              { label: 'RAM Usage', value: ram, color: ram > 80 ? '#FF5252' : '#4CAF50', icon: <MemoryStick size={14} /> },
              { label: 'Storage Used', value: mockSystemHealth.storage, color: '#FFC107', icon: <HardDrive size={14} /> },
            ].map((m, i) => (
              <div key={i} className="space-y-1">
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-2">
                    <span style={{ color: m.color }}>{m.icon}</span>
                    <span className="text-xs text-sentinel-textMuted">{m.label}</span>
                  </div>
                  <span className="text-xs font-mono font-bold" style={{ color: m.color }}>
                    {Math.round(m.value)}%
                  </span>
                </div>
                <div className="progress-bar">
                  <motion.div
                    className="progress-fill"
                    style={{ background: m.color, width: `${m.value}%` }}
                    animate={{ width: `${m.value}%` }}
                    transition={{ duration: 0.8, ease: 'easeOut' }}
                  />
                </div>
              </div>
            ))}
          </div>

          <div className="mt-4 pt-3 border-t border-sentinel-border">
            <p className="text-xs text-sentinel-textMuted mb-2">Service Status</p>
            <div className="grid grid-cols-2 gap-2">
              {Object.entries(mockSystemHealth.services).map(([svc, status]) => (
                <div key={svc} className="flex items-center gap-2">
                  <span className={status === 'online' ? 'status-online' : 'status-critical'} />
                  <span className="text-xs text-sentinel-textMuted capitalize">{svc.replace(/([A-Z])/g, ' $1')}</span>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Recent Activity */}
        <div className="glass-card p-5">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-sm font-semibold text-sentinel-text">Recent Operations</h3>
            <span className="text-xs text-sentinel-primary cursor-pointer hover:underline">View All →</span>
          </div>
          <div className="space-y-2">
            {mockTranslationHistory.slice(0, 5).map((item) => (
              <div key={item.id} className="flex items-center gap-3 p-3 rounded-xl transition-all duration-200 hover:bg-white/3"
                style={{ border: '1px solid rgba(255,255,255,0.04)' }}>
                <div className="flex-shrink-0">
                  {item.status === 'completed' ? (
                    <CheckCircle size={16} className="text-sentinel-accent" />
                  ) : (
                    <AlertTriangle size={16} className="text-sentinel-critical" />
                  )}
                </div>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2">
                    <span className="text-xs font-medium text-sentinel-text capitalize">{item.type}</span>
                    <span className="text-sentinel-textMuted text-xs">•</span>
                    <span className="text-xs text-sentinel-textMuted">{item.sourceLanguage} → EN</span>
                  </div>
                  <div className="flex items-center gap-2 mt-0.5">
                    <span className="text-xs text-sentinel-textMuted">{item.docClass}</span>
                    <span className="text-xs font-mono text-sentinel-primary">{item.ocrAccuracy.toFixed(1)}% OCR</span>
                  </div>
                </div>
                <div className="text-right flex-shrink-0">
                  <span className={`badge ${item.status === 'completed' ? 'badge-accent' : 'badge-critical'} text-xs`}>
                    {item.status}
                  </span>
                  <p className="text-xs text-sentinel-textMuted mt-1">{item.latency}ms</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </motion.div>

      {/* Offline Status Banner */}
      <motion.div variants={itemVariants}>
        <div
          className="glass-card p-4 flex items-center gap-4"
          style={{ borderColor: 'rgba(76,175,80,0.25)' }}
        >
          <div className="w-10 h-10 rounded-xl flex items-center justify-center flex-shrink-0"
            style={{ background: 'rgba(76,175,80,0.12)', border: '1px solid rgba(76,175,80,0.25)' }}>
            <WifiOff size={18} className="text-sentinel-accent" />
          </div>
          <div className="flex-1">
            <p className="text-sm font-semibold text-sentinel-text">
              🔒 Fully Air-Gapped Operation Mode Active
            </p>
            <p className="text-xs text-sentinel-textMuted mt-0.5">
              All AI models loaded locally. Zero cloud connectivity. All translations encrypted at rest. Privacy guaranteed.
            </p>
          </div>
          <div className="flex flex-col items-end gap-1">
            <span className="badge-accent text-xs">SECURE</span>
            <span className="text-xs font-mono text-sentinel-textMuted">NO EGRESS</span>
          </div>
        </div>
      </motion.div>
    </motion.div>
  );
};

export default Dashboard;
