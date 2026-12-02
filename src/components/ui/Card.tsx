import React from 'react';
import { motion } from 'framer-motion';
import { cn } from '../../utils/cn';

interface CardProps {
  children: React.ReactNode;
  className?: string;
  hover?: boolean;
  glow?: boolean;
  gradient?: boolean;
  onClick?: () => void;
}

export const Card: React.FC<CardProps> = ({ 
  children, className, hover = false, glow = false, gradient = false, onClick 
}) => {
  return (
    <motion.div
      onClick={onClick}
      whileHover={hover ? { y: -2, scale: 1.005 } : {}}
      transition={{ type: 'spring', stiffness: 300, damping: 20 }}
      className={cn(
        'glass-card p-5',
        hover && 'cursor-pointer transition-all duration-300 hover:border-sentinel-primary/30 hover:shadow-glow-primary/20',
        glow && 'animate-border-glow',
        gradient && 'gradient-border',
        className
      )}
    >
      {children}
    </motion.div>
  );
};

interface StatCardProps {
  title: string;
  value: string | number;
  change?: string;
  icon: React.ReactNode;
  color?: 'primary' | 'accent' | 'warning' | 'critical';
  subtitle?: string;
}

const colorMap = {
  primary: { bg: 'rgba(0,229,255,0.1)', text: '#00E5FF', border: 'rgba(0,229,255,0.2)' },
  accent: { bg: 'rgba(76,175,80,0.1)', text: '#4CAF50', border: 'rgba(76,175,80,0.2)' },
  warning: { bg: 'rgba(255,193,7,0.1)', text: '#FFC107', border: 'rgba(255,193,7,0.2)' },
  critical: { bg: 'rgba(255,82,82,0.1)', text: '#FF5252', border: 'rgba(255,82,82,0.2)' },
};

export const StatCard: React.FC<StatCardProps> = ({ 
  title, value, change, icon, color = 'primary', subtitle 
}) => {
  const colors = colorMap[color];
  return (
    <motion.div
      whileHover={{ y: -3, scale: 1.02 }}
      transition={{ type: 'spring', stiffness: 300, damping: 20 }}
      className="glass-card p-5 cursor-default"
      style={{ borderColor: colors.border }}
    >
      <div className="flex items-start justify-between mb-4">
        <div
          className="w-11 h-11 rounded-xl flex items-center justify-center"
          style={{ background: colors.bg }}
        >
          <span style={{ color: colors.text }}>{icon}</span>
        </div>
        {change && (
          <span className={cn(
            'text-xs font-semibold px-2 py-1 rounded-lg',
            change.startsWith('+') ? 'text-sentinel-accent bg-sentinel-accent/10' : 'text-sentinel-critical bg-sentinel-critical/10'
          )}>
            {change}
          </span>
        )}
      </div>
      <div className="space-y-1">
        <p className="text-2xl font-bold font-display" style={{ color: colors.text }}>
          {value}
        </p>
        <p className="text-sm font-medium text-sentinel-text">{title}</p>
        {subtitle && <p className="text-xs text-sentinel-textMuted">{subtitle}</p>}
      </div>
    </motion.div>
  );
};

export default Card;
