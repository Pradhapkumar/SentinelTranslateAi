import React, { useEffect, useRef } from 'react';

const WorldMap: React.FC = () => {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const W = canvas.width;
    const H = canvas.height;

    // Generate dots in approximate world map pattern using an image-like approach
    const drawMap = () => {
      ctx.clearRect(0, 0, W, H);

      // Draw grid dots
      const cols = 160;
      const rows = 80;
      const dotSize = 1.5;

      for (let row = 0; row < rows; row++) {
        for (let col = 0; col < cols; col++) {
          const lon = (col / cols) * 360 - 180;
          const lat = 90 - (row / rows) * 180;

          if (isLand(lat, lon)) {
            const x = (col / cols) * W;
            const y = (row / rows) * H;
            const opacity = 0.3 + Math.random() * 0.3;
            ctx.beginPath();
            ctx.arc(x, y, dotSize, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(0,229,255,${opacity})`;
            ctx.fill();
          }
        }
      }

      // Draw animated ping points (intelligence hotspots)
      const hotspots = [
        { x: W * 0.52, y: H * 0.35, label: 'New Delhi' },
        { x: W * 0.72, y: H * 0.32, label: 'Beijing' },
        { x: W * 0.45, y: H * 0.28, label: 'Moscow' },
        { x: W * 0.26, y: H * 0.32, label: 'London' },
        { x: W * 0.19, y: H * 0.35, label: 'Washington' },
        { x: W * 0.83, y: H * 0.55, label: 'Sydney' },
      ];

      hotspots.forEach((hs) => {
        // Ping circle
        const t = Date.now() / 1000;
        const pingSize = (Math.sin(t * 2) + 1) * 8 + 4;
        ctx.beginPath();
        ctx.arc(hs.x, hs.y, pingSize, 0, Math.PI * 2);
        ctx.strokeStyle = 'rgba(0,229,255,0.4)';
        ctx.lineWidth = 1;
        ctx.stroke();

        ctx.beginPath();
        ctx.arc(hs.x, hs.y, 3, 0, Math.PI * 2);
        ctx.fillStyle = '#00E5FF';
        ctx.fill();

        // Label
        ctx.fillStyle = 'rgba(0,229,255,0.7)';
        ctx.font = '9px JetBrains Mono, monospace';
        ctx.fillText(hs.label, hs.x + 6, hs.y - 4);
      });

      // Draw connection lines between hotspots
      hotspots.forEach((hs, i) => {
        const next = hotspots[(i + 1) % hotspots.length];
        const grad = ctx.createLinearGradient(hs.x, hs.y, next.x, next.y);
        grad.addColorStop(0, 'rgba(0,229,255,0.1)');
        grad.addColorStop(0.5, 'rgba(0,229,255,0.05)');
        grad.addColorStop(1, 'rgba(0,229,255,0.1)');
        ctx.beginPath();
        ctx.moveTo(hs.x, hs.y);
        // Curved line
        const mx = (hs.x + next.x) / 2;
        const my = (hs.y + next.y) / 2 - 30;
        ctx.quadraticCurveTo(mx, my, next.x, next.y);
        ctx.strokeStyle = grad;
        ctx.lineWidth = 0.8;
        ctx.stroke();
      });
    };

    let animId: number;
    const loop = () => {
      drawMap();
      animId = requestAnimationFrame(loop);
    };
    loop();
    return () => cancelAnimationFrame(animId);
  }, []);

  return (
    <canvas
      ref={canvasRef}
      width={900}
      height={450}
      style={{ width: '100%', height: '100%', opacity: 0.7 }}
    />
  );
};

// Simplified land detection (bounding boxes for major continents)
function isLand(lat: number, lon: number): boolean {
  // North America
  if (lat > 15 && lat < 70 && lon > -170 && lon < -55) return true;
  // South America
  if (lat > -55 && lat < 15 && lon > -82 && lon < -34) return true;
  // Europe
  if (lat > 35 && lat < 72 && lon > -12 && lon < 40) return true;
  // Africa
  if (lat > -35 && lat < 38 && lon > -20 && lon < 52) return true;
  // Asia
  if (lat > 0 && lat < 75 && lon > 25 && lon < 145) return true;
  // Southeast Asia / Indonesia
  if (lat > -10 && lat < 20 && lon > 95 && lon < 145) return true;
  // Australia
  if (lat > -40 && lat < -10 && lon > 112 && lon < 154) return true;
  // Greenland
  if (lat > 60 && lat < 85 && lon > -60 && lon < -18) return true;
  // Japan / Korea
  if (lat > 30 && lat < 45 && lon > 128 && lon < 146) return true;
  return false;
}

export default WorldMap;
