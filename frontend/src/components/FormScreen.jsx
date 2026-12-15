import { useState } from 'react';
import OPTIONS, { budgetText, label, LIMITS } from '../options';
import { Present } from './Icons';

/** 하나만 고르는 칩 목록 */
function Choice({ items, value, onChange, allowEmpty }) {
  return (
    <div className="chips">
      {items.map((o) => (
        <button
          key={o.key}
          type="button"
          className={`chip ${value === o.key ? 'is-on' : ''}`}
          aria-pressed={value === o.key}
          onClick={() => onChange(allowEmpty && value === o.key ? null : o.key)}
        >
          {o.label}
        </button>
      ))}
    </div>
  );
}

/** 여러 개 고르는 칩 목록 (최대 limit 개) */
function Multi({ items, values, onChange, limit }) {
  const toggle = (key) => {
    if (values.includes(key)) onChange(values.filter((v) => v !== key));
    else if (values.length < limit) onChange([...values, key]);
  };
  return (
    <div className="chips">
      {items.map((o) => {
        const on = values.includes(o.key);
        return (
          <button
            key={o.key}
            type="button"
            className={`chip ${on ? 'is-on' : ''}`}
            aria-pressed={on}
            disabled={!on && values.length >= limit}
            onClick={() => toggle(o.key)}
          >
            {o.label}
          </button>
        );
      })}
    </div>
  );
}

function Section({ no, title, hint, children }) {
  return (
    <section className="q">
      <header className="q__head">
        <span className="q__no">{no}</span>
        <h2 className="q__title">{title}</h2>
        {hint && <span className="q__hint">{hint}</span>}
      </header>
      {children}
    </section>
  );
}

/** 오른쪽 선물 상자 + 손글씨 태그 — 고른 조건이 태그에 바로 적힘 */
function GiftPreview({ c, missing, onSubmit }) {
  const who = [label('relations', c.relation), c.age && label('ages', c.age), c.gender !== 'any' && label('genders', c.gender)]
    .filter(Boolean)
    .join(', ');
  const rows = [
    ['To.', who],
    ['날', label('occasions', c.occasion)],
    ['예산', budgetText(c)],
    ['좋아함', c.interests.map((k) => label('interests', k)).join(', ')],
    ['느낌', c.styles.map((k) => label('styles', k)).join(', ')],
    ['빼 주세요', c.avoid],
  ];
  const filled = rows.filter(([, v]) => v).length;
  return (
    <aside className="preview">
      {/* 조건을 채울 때마다 상자가 살짝 들썩 */}
      <div className="preview__stage" key={filled}>
        <Present wrap={0} size="lg" className="preview__present" />
      </div>
      <div className="tag">
        <span className="tag__string" aria-hidden="true" />
        <span className="tag__hole" aria-hidden="true" />
        <dl className="tag__rows">
          {rows.map(([k, v]) => (
            <div key={k} className={v ? '' : 'is-empty'}>
              <dt>{k}</dt>
              <dd>{v || '...'}</dd>
            </div>
          ))}
        </dl>
        {c.note && <p className="tag__note">{c.note}</p>}
      </div>
      <button type="button" className="btn btn--primary btn--block btn--lg" onClick={onSubmit} disabled={missing.length > 0}>
        선물 포장 맡기기
      </button>
      <p className="preview__hint">{missing.length ? `${missing.join(', ')}을(를) 골라 주세요.` : '많이 적을수록 더 잘 골라 드려요.'}</p>
    </aside>
  );
}

export default function FormScreen({ initial, status, onSubmit }) {
  const [c, setC] = useState(initial);
  const set = (patch) => setC((prev) => ({ ...prev, ...patch }));

  const presetOn = (b) => b.min === c.budgetMin && b.max === c.budgetMax;
  const setBudget = (field, value) => {
    const n = Math.max(0, Math.round(Number(value) * 10000) || 0);
    set({ [field]: n });
  };

  const budgetOk = c.budgetMax > 0 && c.budgetMin <= c.budgetMax;
  const missing = [!c.relation && '받는 사람', !c.occasion && '상황', !budgetOk && '예산'].filter(Boolean);

  return (
    <>
      <section className="hero">
        <div className="container hero__inner">
          <div>
            <h1 className="hero__title">누구에게 줄 선물인가요?</h1>
            <p className="hero__lead">
              받는 사람, 어떤 날, 예산만 알려 주면 골라 드려요. 좋아하는 걸 더 적을수록 이유가 구체적으로 나와요.
              {status && !status.ai && <span className="hero__note"> (지금은 AI 키 없이 기본 목록으로 골라요)</span>}
            </p>
          </div>
          <div className="hero__presents" aria-hidden="true">
            <Present wrap={1} size="sm" />
            <Present wrap={2} size="lg" />
            <Present wrap={3} size="md" />
          </div>
        </div>
      </section>
    <div className="container compose">
      <div className="compose__form">

        <Section no="1" title="받는 사람">
          <Choice items={OPTIONS.relations} value={c.relation} onChange={(v) => set({ relation: v })} />
          <div className="q__row">
            <div>
              <p className="q__sub">나이대</p>
              <Choice items={OPTIONS.ages} value={c.age} onChange={(v) => set({ age: v })} allowEmpty />
            </div>
            <div>
              <p className="q__sub">성별</p>
              <Choice items={OPTIONS.genders} value={c.gender} onChange={(v) => set({ gender: v })} />
            </div>
          </div>
        </Section>

        <Section no="2" title="어떤 날인가요">
          <Choice items={OPTIONS.occasions} value={c.occasion} onChange={(v) => set({ occasion: v })} />
        </Section>

        <Section no="3" title="예산">
          <div className="chips">
            {OPTIONS.budgets.map((b) => (
              <button
                key={b.label}
                type="button"
                className={`chip ${presetOn(b) ? 'is-on' : ''}`}
                aria-pressed={presetOn(b)}
                onClick={() => set({ budgetMin: b.min, budgetMax: b.max })}
              >
                {b.label}
              </button>
            ))}
          </div>
          <div className="budget">
            <label>
              <input
                type="number"
                min="0"
                step="1"
                value={c.budgetMin / 10000}
                onChange={(e) => setBudget('budgetMin', e.target.value)}
                aria-label="최소 예산(만원)"
              />
              <span>만원부터</span>
            </label>
            <label>
              <input
                type="number"
                min="1"
                step="1"
                value={c.budgetMax / 10000}
                onChange={(e) => setBudget('budgetMax', e.target.value)}
                aria-label="최대 예산(만원)"
              />
              <span>만원까지</span>
            </label>
            {!budgetOk && <span className="error">최대 예산이 최소보다 커야 해요.</span>}
          </div>
        </Section>

        <Section no="4" title="좋아하는 것" hint={`${c.interests.length}/${LIMITS.interests}`}>
          <Multi items={OPTIONS.interests} values={c.interests} onChange={(v) => set({ interests: v })} limit={LIMITS.interests} />
        </Section>

        <Section no="5" title="어떤 선물이면 좋을까요" hint="여러 개 선택">
          <Multi items={OPTIONS.styles} values={c.styles} onChange={(v) => set({ styles: v })} limit={LIMITS.styles} />
        </Section>

        <Section no="6" title="더 알려 줄 것">
          <div className="q__fields">
            <label className="field">
              <span>피하고 싶은 것</span>
              <input
                value={c.avoid}
                maxLength={100}
                placeholder="예: 향 나는 것, 술, 이미 있는 텀블러"
                onChange={(e) => set({ avoid: e.target.value })}
              />
            </label>
            <label className="field">
              <span>메모</span>
              <input
                value={c.note}
                maxLength={200}
                placeholder="예: 요즘 홈카페에 빠졌고, 아침마다 커피를 내려 마셔요"
                onChange={(e) => set({ note: e.target.value })}
              />
            </label>
          </div>
        </Section>
      </div>

      <GiftPreview c={c} missing={missing} onSubmit={() => onSubmit(c)} />
    </div>
    </>
  );
}
