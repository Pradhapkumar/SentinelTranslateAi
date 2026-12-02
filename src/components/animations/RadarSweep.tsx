import React from 'react';

interface RadarProps {
  size?: number;
}

const RadarSweep: React.FC<RadarProps> = ({ size = 200 }) => {
  const r = size / 2;
  const rings = [0.25, 0.5, 0.75, 1.0];
  
  return (
    <div style={{ width: size, height: size, position: 'relative' }}>
      <svg width={size} height={size} style={{ position: 'absolute', top: 0, left: 0 }}>
        {/* Rings */}
        {rings.map((ratio, i) => (
          <circle
            key={i}
            cx={r} cy={r}
            r={r * ratio}
            fill="none"
            stroke="rgba(0,229,255,0.15)"
            strokeWidth="1"
          />
        ))}
        
        {/* Cross hairs */}
        <line x1={r} y1={0} x2={r} y2={size} stroke="rgba(0,229,255,0.1)" strokeWidth="1" />
        <line x1={0} y1={r} x2={size} y2={r} stroke="rgba(0,229,255,0.1)" strokeWidth="1" />
        
        {/* Blips */}
        <circle cx={r * 0.6 + r} cy={r * 0.3 + 5} r="3" fill="#4CAF50" opacity="0.8" />
        <circle cx={r * 0.4} cy={r * 0.7 + r * 0.2} r="2.5" fill="#00E5FF" opacity="0.6" />
        <circle cx={r + r * 0.5} cy={r + r * 0.4} r="2" fill="#FFC107" opacity="0.7" />
        
        {/* Sweep gradient (CSS animated) */}
        <defs>
          <radialGradient id="sweep-grad" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor="rgba(0,229,255,0)" />
            <stop offset="70%" stopColor="rgba(0,229,255,0.05)" />
            <stop offset="100%" stopColor="rgba(0,229,255,0.2)" />
          </radialGradient>
        </defs>
        
        {/* Rotating sweep line */}
        <g style={{ transformOrigin: `${r}px ${r}px`, animation: 'radarSweep 4s linear infinite' }}>
          <line
            x1={r} y1={r}
            x2={r} y2={5}
            stroke="#00E5FF"
            strokeWidth="1.5"
            opacity="0.8"
          />
          {/* Sweep trail */}
          <path
            d={`M ${r} ${r} L ${r} 5 A ${r - 5} ${r - 5} 0 0 0 ${r - 40} ${r - 30} Z`}
            fill="rgba(0,229,255,0.04)"
          />
        </g>
        
        {/* Center dot */}
        <circle cx={r} cy={r} r="4" fill="#00E5FF" />
        <circle cx={r} cy={r} r="8" fill="none" stroke="rgba(0,229,255,0.4)" strokeWidth="1">
          <animate attributeName="r" values="4;12;4" dur="2s" repeatCount="indefinite" />
          <animate attributeName="opacity" values="0.6;0;0.6" dur="2s" repeatCount="indefinite" />
        </circle>
      </svg>
    </div>
  );
};

export default RadarSweep;
