import React from 'react';

interface CircularProgressProps {
  value: number;
  max?: number;
  size?: number;
  strokeWidth?: number;
  color?: string;
  label?: string;
  sublabel?: string;
  showPercentage?: boolean;
}

const CircularProgress: React.FC<CircularProgressProps> = ({
  value, max = 100, size = 120, strokeWidth = 8,
  color = '#00E5FF', label, sublabel, showPercentage = true,
}) => {
  const percentage = (value / max) * 100;
  const radius = (size - strokeWidth) / 2;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (percentage / 100) * circumference;
  const cx = size / 2;
  const cy = size / 2;

  return (
    <div className="flex flex-col items-center gap-2">
      <div style={{ position: 'relative', width: size, height: size }}>
        <svg width={size} height={size} style={{ transform: 'rotate(-90deg)' }}>
          {/* Background track */}
          <circle
            cx={cx} cy={cy} r={radius}
            fill="none"
            stroke="rgba(255,255,255,0.05)"
            strokeWidth={strokeWidth}
          />
          {/* Progress arc */}
          <circle
            cx={cx} cy={cy} r={radius}
            fill="none"
            stroke={color}
            strokeWidth={strokeWidth}
            strokeDasharray={circumference}
            strokeDashoffset={offset}
            strokeLinecap="round"
            style={{
              transition: 'stroke-dashoffset 1s ease-in-out',
              filter: `drop-shadow(0 0 6px ${color}80)`,
            }}
          />
          {/* Glow circle */}
          <circle
            cx={cx} cy={cy} r={radius}
            fill="none"
            stroke={color}
            strokeWidth={1}
            strokeDasharray={circumference}
            strokeDashoffset={offset}
            strokeLinecap="round"
            style={{
              transition: 'stroke-dashoffset 1s ease-in-out',
              opacity: 0.3,
              filter: `blur(4px)`,
            }}
          />
        </svg>
        {/* Center text */}
        <div style={{
          position: 'absolute', inset: 0,
          display: 'flex', flexDirection: 'column',
          alignItems: 'center', justifyContent: 'center',
        }}>
          {showPercentage && (
            <span style={{ 
              color, fontFamily: 'JetBrains Mono, monospace',
              fontSize: size > 100 ? '20px' : '14px', fontWeight: 700,
              textShadow: `0 0 10px ${color}80`,
            }}>
              {value}{typeof max === 'number' && max === 100 ? '%' : ''}
            </span>
          )}
        </div>
      </div>
      {label && (
        <div className="text-center">
          <p className="text-sm font-semibold text-sentinel-text">{label}</p>
          {sublabel && <p className="text-xs text-sentinel-textMuted">{sublabel}</p>}
        </div>
      )}
    </div>
  );
};

export default CircularProgress;
