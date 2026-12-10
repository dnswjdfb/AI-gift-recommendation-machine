import { useEffect, useState } from 'react';
import { headline, label, summary } from '../options';
import { Present } from './Icons';
import GiftCard from './GiftCard';

const STEPS = ['받는 사람을 떠올리는 중', '예산에 맞는 선물 고르는 중', '취향에 맞는지 확인하는 중', '포장하고 리본 묶는 중'];

function Loading() {
  const [step, setStep] = useState(0);
  useEffect(() => {
    const t = setInterval(() => setStep((s) => Math.min(s + 1, STEPS.length - 1)), 1400);
    return () => clearInterval(t);
  }, []);
  return (
    <div className="loading">
      <Present wrap={0} size="lg" className="loading__present" />
      <ol className="loading__steps">
        {STEPS.map((s, i) => (
          <li key={s} className={i < step ? 'is-done' : i === step ? 'is-now' : ''}>
            {s}
          </li>
        ))}
      </ol>
    </div>
  );
}

/** 열어 본 선물 번호 — 새 추천이 오면 다시 모두 포장된 상태로 */
function useOpened(result) {
  const [opened, setOpened] = useState(() => new Set());
  useEffect(() => setOpened(new Set()), [result]);
  const open = (i) => setOpened((s) => new Set(s).add(i));
  return [opened, open];
}

export default function ResultScreen({ result, loading, error, isFavorite, onFavorite, onCard, onMore, onCheaper, onEdit }) {
  const c = result?.criteria;
  const items = result?.items ?? [];
  const [opened, open] = useOpened(result);
  const left = items.filter((_, i) => !opened.has(i)).length;
  const to = c ? label('relations', c.relation) : '';

  // 남은 상자를 차례로 하나씩 엽니다
  const openAll = () => {
    const reduce = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
    items.forEach((_, i) => {
      if (!opened.has(i)) setTimeout(() => open(i), reduce ? 0 : 140 * i);
    });
  };

  return (
    <div className="container results">
      <header className="results__head">
        <div>
          <h1 className="title">{c ? headline(c) : '선물 고르는 중'}</h1>
          {c && <p className="results__summary">{summary(c)}</p>}
        </div>
        <button type="button" className="btn" onClick={onEdit}>
          조건 고치기
        </button>
      </header>

      {loading && <Loading />}

      {!loading && error && (
        <div className="empty">
          <p>{error}</p>
          <button type="button" className="btn btn--primary" onClick={onEdit}>
            조건으로 돌아가기
          </button>
        </div>
      )}

      {!loading && !error && result && (
        <>
          {result.notice && <p className="notice">{result.notice}</p>}
          {items.length > 0 && (
            <div className="unwrap-bar">
              <p>
                {left
                  ? <>선물 <b>{items.length}개</b>가 포장되어 왔어요. 상자를 눌러 리본을 풀어 보세요.</>
                  : <>모두 열어 봤어요. 마음에 드는 건 <b>담기</b>로 보관해 두세요.</>}
              </p>
              {left > 0 && (
                <button type="button" className="btn btn--sm" onClick={openAll}>
                  한꺼번에 열기 <span className="unwrap-bar__count">{left}</span>
                </button>
              )}
            </div>
          )}
          {result.items.length === 0 ? (
            <div className="empty">
              <p>조건에 맞는 선물을 찾지 못했어요. 예산이나 조건을 조금 넓혀 보세요.</p>
            </div>
          ) : (
            <div className="gifts">
              {result.items.map((item, i) => (
                <GiftCard
                  key={item.id ?? item.name}
                  item={item}
                  index={i}
                  to={to}
                  opened={opened.has(i)}
                  onOpen={open}
                  saved={isFavorite(item)}
                  onFavorite={onFavorite}
                  onCard={onCard}
                />
              ))}
            </div>
          )}
          <div className="results__more">
            <p>마음에 드는 게 없나요?</p>
            <div className="results__actions">
              <button type="button" className="btn" onClick={onMore}>
                다른 선물 더 보기
              </button>
              <button type="button" className="btn" onClick={onCheaper}>
                예산 낮춰서 다시
              </button>
              <button type="button" className="btn btn--ghost" onClick={onEdit}>
                조건 고치기
              </button>
            </div>
          </div>
        </>
      )}
    </div>
  );
}
