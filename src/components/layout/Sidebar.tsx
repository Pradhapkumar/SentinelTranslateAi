import React from 'react';
import { NavLink, useLocation } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import {
  LayoutDashboard, Image, FileText, Type, ScanLine, History,
  BarChart3, BookOpen, Tag, Settings, Activity, Shield,
  Info, ChevronLeft, ChevronRight, Zap, Globe, Bot
} from 'lucide-react';
import { cn } from '../../utils/cn';

interface SidebarProps {
  open: boolean;
  onToggle: () => void;
}

const navItems = [
  { path: '/dashboard', icon: LayoutDashboard, label: 'Dashboard' },
  { path: '/help', icon: Bot, label: 'AI Helpdesk' },
  { path: '/translate-image', icon: Image, label: 'Translate Image' },
  { path: '/translate-pdf', icon: FileText, label: 'Translate PDF' },
  { path: '/translate-text', icon: Type, label: 'Translate Text' },
  { path: '/ocr-sandbox', icon: ScanLine, label: 'OCR Sandbox' },
  { path: '/history', icon: History, label: 'History' },
  { path: '/analytics', icon: BarChart3, label: 'Analytics' },
  { path: '/knowledge-base', icon: BookOpen, label: 'Knowledge Base' },
  { path: '/ner', icon: Tag, label: 'NER Analysis' },
  { path: '/health', icon: Activity, label: 'System Health' },
  { path: '/audit', icon: Shield, label: 'Audit Log' },
  { path: '/settings', icon: Settings, label: 'Settings' },
  { path: '/about', icon: Info, label: 'About' },
];

const Sidebar: React.FC<SidebarProps> = ({ open, onToggle }) => {
  const location = useLocation();

  return (
    <motion.aside
      initial={false}
      animate={{ width: open ? 240 : 72 }}
      transition={{ type: 'spring', stiffness: 300, damping: 30 }}
      className="relative flex-shrink-0 flex flex-col h-screen"
      style={{
        background: 'rgba(8, 14, 28, 0.95)',
        borderRight: '1px solid rgba(0,229,255,0.1)',
        backdropFilter: 'blur(20px)',
        zIndex: 40,
      }}
    >
      {/* Logo */}
      <div className="flex items-center gap-3 px-4 py-5 border-b border-sentinel-border">
        <div className="w-9 h-9 rounded-xl flex items-center justify-center flex-shrink-0"
          style={{ background: 'linear-gradient(135deg,#00E5FF22,#4CAF5022)', border: '1px solid rgba(0,229,255,0.3)' }}>
          <Globe size={18} className="text-sentinel-primary" />
        </div>
        <AnimatePresence>
          {open && (
            <motion.div
              initial={{ opacity: 0, x: -10 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -10 }}
              transition={{ duration: 0.2 }}
              className="overflow-hidden"
            >
              <p className="font-display font-bold text-sm text-sentinel-primary leading-none tracking-wide">
                SENTINEL
              </p>
              <p className="font-display font-bold text-sm text-white leading-none">
                TRANSLATE AI
              </p>
            </motion.div>
          )}
        </AnimatePresence>
      </div>

      {/* Security badge */}
      <AnimatePresence>
        {open && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            className="mx-3 my-2 px-3 py-2 rounded-lg text-center"
            style={{ background: 'rgba(76,175,80,0.08)', border: '1px solid rgba(76,175,80,0.2)' }}
          >
            <div className="flex items-center justify-center gap-2">
              <span className="status-online" />
              <span className="text-xs font-mono font-semibold text-sentinel-accent">
                OFFLINE • SECURE
              </span>
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Nav items */}
      <nav className="flex-1 overflow-y-auto py-2 px-2 space-y-1">
        {navItems.map(({ path, icon: Icon, label }) => {
          const active = location.pathname === path || (path === '/dashboard' && location.pathname === '/');
          return (
            <NavLink key={path} to={path}>
              <div
                className={cn(
                  'flex items-center gap-3 px-3 py-2.5 rounded-xl transition-all duration-200 cursor-pointer group relative',
                  active
                    ? 'text-sentinel-primary'
                    : 'text-sentinel-textMuted hover:text-sentinel-text'
                )}
                style={active ? {
                  background: 'rgba(0,229,255,0.1)',
                  border: '1px solid rgba(0,229,255,0.2)',
                } : {}}
                title={!open ? label : undefined}
              >
                {/* Active indicator */}
                {active && (
                  <motion.div
                    layoutId="activeIndicator"
                    className="absolute left-0 top-1/2 -translate-y-1/2 w-0.5 h-6 rounded-r-full"
                    style={{ background: '#00E5FF', boxShadow: '0 0 8px #00E5FF' }}
                  />
                )}
                <Icon size={18} className="flex-shrink-0" />
                <AnimatePresence>
                  {open && (
                    <motion.span
                      initial={{ opacity: 0, x: -5 }}
                      animate={{ opacity: 1, x: 0 }}
                      exit={{ opacity: 0, x: -5 }}
                      className="text-sm font-medium whitespace-nowrap"
                    >
                      {label}
                    </motion.span>
                  )}
                </AnimatePresence>
              </div>
            </NavLink>
          );
        })}
      </nav>

      {/* Version */}
      <AnimatePresence>
        {open && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="px-4 py-3 border-t border-sentinel-border"
          >
            <div className="flex items-center gap-2">
              <Zap size={12} className="text-sentinel-primary" />
              <span className="text-xs font-mono text-sentinel-textMuted">v1.0.0-beta • Sensational AI</span>
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Toggle button */}
      <button
        onClick={onToggle}
        className="absolute -right-3 top-1/2 -translate-y-1/2 w-6 h-6 rounded-full flex items-center justify-center"
        style={{
          background: '#0B1220',
          border: '1px solid rgba(0,229,255,0.3)',
          color: '#00E5FF',
          zIndex: 50,
        }}
      >
        {open ? <ChevronLeft size={12} /> : <ChevronRight size={12} />}
      </button>
    </motion.aside>
  );
};

export default Sidebar;
