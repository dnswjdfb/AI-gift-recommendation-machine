// 작은 선 아이콘들 (이모지 대신 사용)
const base = { fill: 'none', stroke: 'currentColor', strokeWidth: 1.6, strokeLinecap: 'round', strokeLinejoin: 'round' };

export function TagIcon({ size = 22 }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" aria-hidden="true" {...base}>
      <path d="M3 12.2V4.5A1.5 1.5 0 0 1 4.5 3h7.7a1.5 1.5 0 0 1 1 .44l7.4 7.4a1.5 1.5 0 0 1 0 2.12l-7.7 7.7a1.5 1.5 0 0 1-2.12 0l-7.4-7.4a1.5 1.5 0 0 1-.38-.66z" />
      <circle cx="8" cy="8" r="1.6" />
    </svg>
  );
}

export function HeartIcon({ filled, size = 18 }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" aria-hidden="true" {...base} fill={filled ? 'currentColor' : 'none'}>
      <path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z" />
    </svg>
  );
}

export function PenIcon({ size = 16 }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" aria-hidden="true" {...base}>
      <path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16z" />
      <path d="M13.5 6.5l4 4" />
    </svg>
  );
}

export function ArrowIcon({ size = 14 }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" aria-hidden="true" {...base}>
      <path d="M7 17L17 7M9 7h8v8" />
    </svg>
  );
}

/** 리본 매듭 (채움) — 로고와 선물 상자 위에 사용 */
export function Bow({ className, color = 'currentColor' }) {
  return (
    <svg className={className} viewBox="0 0 64 36" aria-hidden="true">
      <path
        d="M32 18C24 6 10 2 6 8s2 18 26 10zM32 18c8-12 22-16 26-10s-2 18-26 10z"
        fill={color}
        stroke="var(--ink)"
        strokeWidth="2.2"
        strokeLinejoin="round"
      />
      <path d="M30 19l-9 15 6-1 3 3 2-17zM34 19l9 15-6-1-3 3-2-17z" fill={color} stroke="var(--ink)" strokeWidth="2.2" strokeLinejoin="round" />
      <rect x="27" y="13" width="10" height="10" rx="3" fill={color} stroke="var(--ink)" strokeWidth="2.2" />
    </svg>
  );
}

/** 포장지 무늬가 있는 선물 상자 (CSS 로 그림) */
export function Present({ wrap = 0, size = 'md', className = '' }) {
  return (
    <span className={`present present--${size} wrap-${wrap} ${className}`} aria-hidden="true">
      <Bow className="present__bow" color="var(--bow)" />
      <span className="present__lid" />
      <span className="present__box" />
    </span>
  );
}
