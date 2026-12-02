import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Search, Bell, User, WifiOff, Shield,
  Cpu, Menu, X, Circle
} from 'lucide-react';

interface NavbarProps {
  onMenuToggle: () => void;
}

const Navbar: React.FC<NavbarProps> = ({ onMenuToggle }) => {
  const [time, setTime] = useState(new Date());
  const [searchFocused, setSearchFocused] = useState(false);
  const [notifOpen, setNotifOpen] = useState(false);

  useEffect(() => {
    const id = setInterval(() => setTime(new Date()), 1000);
    return () => clearInterval(id);
  }, []);

  const notifications = [
    { id: 1, text: 'OCR Engine: 3 documents processed', type: 'success', time: '2m ago' },
    { id: 2, text: 'Low confidence detection on doc #47', type: 'warning', time: '8m ago' },
    { id: 3, text: 'Translation Memory updated: +234 entries', type: 'info', time: '1h ago' },
  ];

  return (
    <header
      className="flex items-center gap-4 px-6 py-3 relative z-30"
      style={{
        background: 'rgba(8, 14, 28, 0.95)',
        borderBottom: '1px solid rgba(0,229,255,0.08)',
        backdropFilter: 'blur(20px)',
      }}
    >
      {/* Menu toggle (mobile) */}
      <button
        onClick={onMenuToggle}
        className="lg:hidden p-2 rounded-lg text-sentinel-textMuted hover:text-sentinel-primary transition-colors"
      >
        <Menu size={18} />
      </button>

      {/* Search */}
      <div className="flex-1 max-w-md">
        <div
          className="flex items-center gap-3 px-4 py-2 rounded-xl transition-all duration-200"
          style={{
            background: searchFocused ? 'rgba(0,229,255,0.08)' : 'rgba(255,255,255,0.03)',
            border: `1px solid ${searchFocused ? 'rgba(0,229,255,0.35)' : 'rgba(255,255,255,0.06)'}`,
          }}
        >
          <Search size={15} className="text-sentinel-textMuted" />
          <input
            type="text"
            placeholder="Search documents, translations..."
            className="flex-1 bg-transparent text-sm text-sentinel-text placeholder-sentinel-textMuted outline-none"
            onFocus={() => setSearchFocused(true)}
            onBlur={() => setSearchFocused(false)}
          />
          <kbd className="text-xs text-sentinel-textMuted px-1.5 py-0.5 rounded"
            style={{ border: '1px solid rgba(255,255,255,0.1)' }}>
            ⌘K
          </kbd>
        </div>
      </div>

      <div className="flex items-center gap-3 ml-auto">
        {/* Model Status */}
        <div
          className="hidden md:flex items-center gap-2 px-3 py-1.5 rounded-lg"
          style={{ background: 'rgba(0,229,255,0.06)', border: '1px solid rgba(0,229,255,0.12)' }}
        >
          <Cpu size={13} className="text-sentinel-primary" />
          <span className="text-xs font-mono text-sentinel-primary">IndicTrans2 • ONLINE</span>
        </div>

        {/* Offline Badge */}
        <div
          className="hidden md:flex items-center gap-2 px-3 py-1.5 rounded-lg"
          style={{ background: 'rgba(76,175,80,0.08)', border: '1px solid rgba(76,175,80,0.2)' }}
        >
          <WifiOff size={13} className="text-sentinel-accent" />
          <span className="text-xs font-mono text-sentinel-accent font-semibold">OFFLINE</span>
        </div>

        {/* Security Badge */}
        <div
          className="hidden md:flex items-center gap-2 px-3 py-1.5 rounded-lg"
          style={{ background: 'rgba(0,229,255,0.06)', border: '1px solid rgba(0,229,255,0.15)' }}
        >
          <Shield size={13} className="text-sentinel-primary" />
          <span className="text-xs font-mono text-sentinel-primary">ENCRYPTED</span>
        </div>

        {/* Live Clock */}
        <div className="hidden lg:flex items-center gap-2 px-3 py-1.5">
          <Circle size={6} className="text-sentinel-accent fill-sentinel-accent animate-pulse" />
          <span className="text-xs font-mono text-sentinel-textMuted">
            {time.toLocaleTimeString('en-IN', { hour12: false })}
          </span>
        </div>

        {/* Notifications */}
        <div className="relative">
          <button
            onClick={() => setNotifOpen(!notifOpen)}
            className="relative w-9 h-9 flex items-center justify-center rounded-xl transition-all duration-200"
            style={{ background: 'rgba(255,255,255,0.04)', border: '1px solid rgba(255,255,255,0.06)' }}
          >
            <Bell size={16} className="text-sentinel-textMuted" />
            <span
              className="absolute -top-1 -right-1 w-4 h-4 flex items-center justify-center rounded-full text-xs font-bold"
              style={{ background: '#FF5252', color: '#fff', fontSize: '9px' }}
            >
              3
            </span>
          </button>
          <AnimatePresence>
            {notifOpen && (
              <motion.div
                initial={{ opacity: 0, y: 8, scale: 0.95 }}
                animate={{ opacity: 1, y: 0, scale: 1 }}
                exit={{ opacity: 0, y: 8, scale: 0.95 }}
                className="absolute right-0 top-12 w-80 glass-card p-4 z-50"
                style={{ minWidth: 300 }}
              >
                <div className="flex items-center justify-between mb-3">
                  <h4 className="text-sm font-semibold text-sentinel-text">Notifications</h4>
                  <button onClick={() => setNotifOpen(false)}>
                    <X size={14} className="text-sentinel-textMuted" />
                  </button>
                </div>
                <div className="space-y-2">
                  {notifications.map(n => (
                    <div key={n.id} className="flex gap-3 p-2 rounded-lg hover:bg-white/5 transition-colors">
                      <div className={`w-1.5 h-1.5 rounded-full mt-1.5 flex-shrink-0 ${
                        n.type === 'success' ? 'bg-sentinel-accent' :
                        n.type === 'warning' ? 'bg-sentinel-warning' : 'bg-sentinel-primary'
                      }`} />
                      <div>
                        <p className="text-xs text-sentinel-text">{n.text}</p>
                        <p className="text-xs text-sentinel-textMuted mt-0.5">{n.time}</p>
                      </div>
                    </div>
                  ))}
                </div>
              </motion.div>
            )}
          </AnimatePresence>
        </div>

        {/* Profile */}
        <div className="flex items-center gap-2 cursor-pointer">
          <div
            className="w-9 h-9 rounded-xl flex items-center justify-center"
            style={{ background: 'linear-gradient(135deg,#00E5FF33,#4CAF5033)', border: '1px solid rgba(0,229,255,0.2)' }}
          >
            <User size={16} className="text-sentinel-primary" />
          </div>
          <div className="hidden md:block">
            <p className="text-xs font-semibold text-sentinel-text">AGENT-7</p>
            <p className="text-xs text-sentinel-textMuted">Intelligence Analyst</p>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Navbar;
