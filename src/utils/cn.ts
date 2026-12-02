export function cn(...classes: (string | undefined | null | false)[]): string {
  return classes.filter(Boolean).join(' ');
}

export function formatTime(ms: number): string {
  if (ms < 1000) return `${ms}ms`;
  return `${(ms / 1000).toFixed(1)}s`;
}

export function formatDate(iso: string): string {
  return new Date(iso).toLocaleString('en-IN', {
    day: '2-digit',
    month: 'short',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  });
}

export function getStatusColor(status: string): string {
  switch (status) {
    case 'success': case 'online': case 'completed': return '#4CAF50';
    case 'warning': case 'processing': return '#FFC107';
    case 'error': case 'failed': case 'offline': return '#FF5252';
    default: return '#00E5FF';
  }
}

export function getConfidenceColor(score: number): string {
  if (score >= 90) return '#4CAF50';
  if (score >= 70) return '#FFC107';
  return '#FF5252';
}
