import { useState } from 'react';
import { priceText, REASON_LABEL, won } from '../options';
import { ArrowIcon, Bow, HeartIcon, PenIcon } from './Icons';

const UNWRAP_MS = 720;

/**
 * 포장지 덮개 — 리본을 풀면 양쪽으로 벌어지며 선물이 나옵니다.
 * state: closed → opening(애니메이션) → 부모가 opened 로 바꾸면 사라짐
 */
function Wrapping({ index, to, opening, onOpen }) {
  return (
    <button
      type="button"
      className={`cover ${opening ? 'is-opening' : ''}`}
      onClick={onOpen}
      disabled={opening}
      aria-label={`${index + 1}번 선물 열어 보기`}
    >
      <span className="cover__half cover__half--l" />
      <span className="cover__half cover__half--r" />
      <span className="cover__ribbon cover__ribbon--v" />
      <span className="cover__ribbon cover__ribbon--h" />
      <Bow className="cover__bow" color="var(--bow)" />
      {/* 받는 사람 이름이 길면(연인·배우자 등) 태그를 왼쪽으로 당기고 글씨를 줄여 카드 밖으로 나가지 않게 */}
      <span className={`cover__tag ${to && to.length > 4 ? 'cover__tag--long' : ''}`}>
        <span className="cover__no">No.{index + 1}</span>
        {to && <span className="cover__to">To. {to}</span>}
      </span>
      <span className="cover__hint">리본 풀기</span>
    </button>
  );
}

/** 추천 선물 한 개 — 포장된 상자. opened 가 false 면 포장지에 싸여 있음 */
export default function GiftCard({ item, index, to, opened = true, onOpen, saved, onFavorite, onCard, onRemove }) {
  const [opening, setOpening] = useState(false);
  const products = item.products ?? [];

  const open = () => {
    if (opening) return;
    setOpening(true);
    const reduce = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
    setTimeout(() => onOpen?.(index), reduce ? 0 : UNWRAP_MS);
  };

  return (
    <article
      className={`gift wrap-${index % 5} ${opened ? 'is-open' : 'is-wrapped'}`}
      style={{ '--i': index }}
      aria-label={opened ? item.name : `${index + 1}번 선물 (포장됨)`}
    >
      {!opened && <Wrapping index={index} to={to} opening={opening} onOpen={open} />}
      {/* 포장지 뚜껑 + 리본 */}
      <div className="gift__lid" aria-hidden="true">
        <Bow className="gift__bow" color="var(--bow)" />
      </div>
      <div className="gift__body" {...(opened ? {} : { inert: '', 'aria-hidden': true })}>
      <header className="gift__head">
        <span className="gift__cat">{item.category}</span>
        <span className="gift__price">{priceText(item.priceMin, item.priceMax)}</span>
      </header>
      <h3 className="gift__name">{item.name}</h3>
      {item.summary && <p className="gift__summary">{item.summary}</p>}

      <ul className="gift__reasons">
        {(item.reasons ?? []).map((r, i) => (
          <li key={i}>
            <span className={`reason reason--${r.tag}`}>{REASON_LABEL[r.tag] ?? r.tag}</span>
            {r.text}
          </li>
        ))}
      </ul>

      {products.length > 0 ? (
        <ul className="gift__products">
          {products.map((p) => (
            <li key={p.link}>
              <a href={p.link} target="_blank" rel="noreferrer" title={p.title}>
                {p.image && <img src={p.image} alt="" loading="lazy" />}
                <span className="gift__product-price">{won(p.price)}</span>
                <span className="gift__product-mall">{p.mall}</span>
              </a>
            </li>
          ))}
        </ul>
      ) : null}

      <footer className="gift__foot">
        {item.searchUrl && (
          <a className="gift__search" href={item.searchUrl} target="_blank" rel="noreferrer">
            쇼핑몰에서 보기 <ArrowIcon />
          </a>
        )}
        <div className="gift__actions">
          {onCard && (
            <button type="button" className="icon-btn" onClick={() => onCard(item)} title="카드 문구 쓰기">
              <PenIcon />
              <span>카드 문구</span>
            </button>
          )}
          {onRemove ? (
            <button type="button" className="icon-btn" onClick={() => onRemove(item)}>
              <span>빼기</span>
            </button>
          ) : (
            <button
              type="button"
              className={`icon-btn ${saved ? 'is-saved' : ''}`}
              onClick={() => onFavorite(item)}
              aria-pressed={saved}
              title={saved ? '보관함에서 빼기' : '보관함에 담기'}
            >
              <HeartIcon filled={saved} />
              <span>{saved ? '담음' : '담기'}</span>
            </button>
          )}
        </div>
      </footer>
      </div>
    </article>
  );
}
