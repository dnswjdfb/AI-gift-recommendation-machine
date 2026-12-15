// 백엔드와 같은 선택지 파일을 사용 (shared/options.json)
import OPTIONS from '../../shared/options.json';

export default OPTIONS;

const maps = Object.fromEntries(
  Object.entries(OPTIONS).map(([group, list]) => [group, Object.fromEntries(list.filter((o) => o.key).map((o) => [o.key, o.label]))])
);
export const label = (group, key) => maps[group]?.[key] ?? '';

export const LIMITS = { interests: 5, styles: 4 };

export const EMPTY_CRITERIA = {
  relation: null,
  gender: 'any',
  age: null,
  occasion: null,
  budgetMin: 30000,
  budgetMax: 50000,
  interests: [],
  styles: [],
  avoid: '',
  note: '',
};

export function won(n) {
  if (n >= 10000 && n % 10000 === 0) return `${(n / 10000).toLocaleString()}만원`;
  if (n >= 10000) return `${(n / 10000).toFixed(1).replace(/\.0$/, '')}만원`;
  return `${n.toLocaleString()}원`;
}

export const priceText = (lo, hi) => (lo === hi ? won(hi) : `${won(lo)} ~ ${won(hi)}`);
export const budgetText = (c) => (c.budgetMin ? `${won(c.budgetMin)} ~ ${won(c.budgetMax)}` : `${won(c.budgetMax)} 이하`);

/** 조건 한 줄 요약: "부모님 · 50대 · 생일 · 5만원 ~ 10만원" */
export function summary(c) {
  return [
    label('relations', c.relation),
    c.age && label('ages', c.age),
    c.gender !== 'any' && label('genders', c.gender),
    label('occasions', c.occasion),
    budgetText(c),
  ]
    .filter(Boolean)
    .join(' · ');
}

export const REASON_LABEL = {
  budget: '예산',
  relation: '관계',
  occasion: '상황',
  interest: '취향',
  style: '스타일',
  age: '나이',
};

/** 결과 제목용 문장: "부모님께 드릴 생일 선물" */
const HONORIFIC = ['parent', 'teacher'];
const OCCASION_WORD = { casual: '깜짝', thanks: '감사', congrats: '축하', cheer: '응원', holiday: '명절·연말' };
export function headline(c) {
  const who = label('relations', c.relation);
  const verb = HONORIFIC.includes(c.relation) ? '께 드릴' : '에게 줄';
  const occ = OCCASION_WORD[c.occasion] ?? label('occasions', c.occasion);
  return `${who}${verb} ${occ} 선물`;
}
