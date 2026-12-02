import React from 'react';
import { motion } from 'framer-motion';
import {
  TrendingUp, Target, Zap
} from 'lucide-react';
import {
  AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  BarChart, Bar, PieChart, Pie, Cell, LineChart, Line
} from 'recharts';
import { mockAnalyticsData } from '../../data/mockData';
import CircularProgress from '../../components/ui/CircularProgress';

const COLORS = ['#00E5FF', '#4CAF50', '#FFC107', '#FF5252', '#CE93D8', '#64B5F6'];

const Analytics: React.FC = () => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-5"
    >
      <div>
        <h1 className="text-2xl font-display font-bold text-sentinel-text">Analytics</h1>
        <p className="text-sm text-sentinel-textMuted mt-0.5">
          Operational metrics and performance analytics
        </p>
      </div>

      {/* KPI Row */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {[
          { label: 'Total Documents', value: '304', change: '+18%', color: '#00E5FF', icon: Target },
          { label: 'Avg OCR Accuracy', value: '96.1%', change: '+0.8%', color: '#4CAF50', icon: TrendingUp },
          { label: 'Avg Translation', value: '94.5%', change: '+1.2%', color: '#4CAF50', icon: TrendingUp },
          { label: 'Avg Latency', value: '2.4s', change: '-12%', color: '#FFC107', icon: Zap },
        ].map((k, i) => (
          <motion.div
            key={i}
            whileHover={{ y: -2 }}
            className="glass-card p-5"
            style={{ borderColor: `${k.color}20` }}
          >
            <div className="flex justify-between items-start mb-3">
              <div className="w-9 h-9 rounded-xl flex items-center justify-center"
                style={{ background: `${k.color}15` }}>
                <k.icon size={18} style={{ color: k.color }} />
              </div>
              <span className={`text-xs font-bold px-2 py-0.5 rounded-lg ${
                k.change.startsWith('+') && k.label !== 'Avg Latency'
                  ? 'text-sentinel-accent bg-sentinel-accent/10'
                  : 'text-sentinel-accent bg-sentinel-accent/10'
              }`}>
                {k.change}
              </span>
            </div>
            <p className="text-2xl font-display font-black" style={{ color: k.color }}>{k.value}</p>
            <p className="text-xs text-sentinel-textMuted mt-0.5">{k.label}</p>
          </motion.div>
        ))}
      </div>

      {/* Main charts */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-5">
        {/* Area chart */}
        <div className="glass-card p-5 lg:col-span-2">
          <h3 className="text-sm font-semibold text-sentinel-text mb-4">Weekly Volume & Accuracy</h3>
          <ResponsiveContainer width="100%" height={220}>
            <AreaChart data={mockAnalyticsData.daily}>
              <defs>
                <linearGradient id="grad1" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#00E5FF" stopOpacity={0.3} />
                  <stop offset="95%" stopColor="#00E5FF" stopOpacity={0} />
                </linearGradient>
                <linearGradient id="grad2" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#4CAF50" stopOpacity={0.3} />
                  <stop offset="95%" stopColor="#4CAF50" stopOpacity={0} />
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} />
              <Tooltip contentStyle={{ background: 'rgba(15,26,46,0.95)', border: '1px solid rgba(0,229,255,0.2)', borderRadius: 10 }} />
              <Area type="monotone" dataKey="documents" stroke="#00E5FF" fill="url(#grad1)" name="Documents" />
            </AreaChart>
          </ResponsiveContainer>
        </div>

        {/* Pie */}
        <div className="glass-card p-5">
          <h3 className="text-sm font-semibold text-sentinel-text mb-4">Language Distribution</h3>
          <ResponsiveContainer width="100%" height={170}>
            <PieChart>
              <Pie data={mockAnalyticsData.languages} cx="50%" cy="50%" innerRadius={40} outerRadius={65} paddingAngle={3} dataKey="value">
                {mockAnalyticsData.languages.map((_, i) => <Cell key={i} fill={COLORS[i % COLORS.length]} />)}
              </Pie>
              <Tooltip contentStyle={{ background: 'rgba(15,26,46,0.95)', border: '1px solid rgba(0,229,255,0.2)', borderRadius: 10 }} />
            </PieChart>
          </ResponsiveContainer>
          <div className="space-y-1.5 mt-2">
            {mockAnalyticsData.languages.map((l, i) => (
              <div key={i} className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <div className="w-2 h-2 rounded-full" style={{ background: COLORS[i % COLORS.length] }} />
                  <span className="text-xs text-sentinel-textMuted">{l.name}</span>
                </div>
                <span className="text-xs font-mono font-bold" style={{ color: COLORS[i % COLORS.length] }}>{l.value}%</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Accuracy trend + doc types */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
        <div className="glass-card p-5">
          <h3 className="text-sm font-semibold text-sentinel-text mb-4">Accuracy Trend</h3>
          <ResponsiveContainer width="100%" height={180}>
            <LineChart data={mockAnalyticsData.daily}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" tick={{ fontSize: 11 }} />
              <YAxis domain={[90, 100]} tick={{ fontSize: 11 }} />
              <Tooltip contentStyle={{ background: 'rgba(15,26,46,0.95)', border: '1px solid rgba(0,229,255,0.2)', borderRadius: 10 }} />
              <Line type="monotone" dataKey="accuracy" stroke="#4CAF50" strokeWidth={2} dot={{ fill: '#4CAF50', r: 3 }} name="Accuracy %" />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="glass-card p-5">
          <h3 className="text-sm font-semibold text-sentinel-text mb-4">Document Classification</h3>
          <ResponsiveContainer width="100%" height={180}>
            <BarChart data={mockAnalyticsData.docTypes} layout="vertical">
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis type="number" tick={{ fontSize: 11 }} />
              <YAxis dataKey="name" type="category" tick={{ fontSize: 11 }} width={80} />
              <Tooltip contentStyle={{ background: 'rgba(15,26,46,0.95)', border: '1px solid rgba(0,229,255,0.2)', borderRadius: 10 }} />
              <Bar dataKey="value" fill="#00E5FF" radius={[0, 4, 4, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Quality gauges */}
      <div className="glass-card p-5">
        <h3 className="text-sm font-semibold text-sentinel-text mb-6">Quality Metrics Dashboard</h3>
        <div className="flex flex-wrap justify-around gap-6">
          <CircularProgress value={96.8} size={130} strokeWidth={10} color="#00E5FF" label="OCR Accuracy" sublabel="PaddleOCR v2.7" />
          <CircularProgress value={94.2} size={130} strokeWidth={10} color="#4CAF50" label="Translation Quality" sublabel="IndicTrans2" />
          <CircularProgress value={98.7} size={130} strokeWidth={10} color="#FFC107" label="Language Detection" sublabel="FastText LID" />
          <CircularProgress value={95.9} size={130} strokeWidth={10} color="#CE93D8" label="Overall Trust Score" sublabel="Composite" />
        </div>
      </div>
    </motion.div>
  );
};

export default Analytics;
