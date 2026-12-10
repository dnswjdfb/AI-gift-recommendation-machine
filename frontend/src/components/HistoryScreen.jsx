import { useEffect, useState } from 'react';
import { api } from '../api';
import { summary } from '../options';

function formatDate(s) {
  // SQLite CURRENT_TIMESTAMP 는 UTC
  const d = new Date(s.replace(' ', 'T') + 'Z');
  return `${d.getMonth() + 1}월 ${d.getDate()}일 ${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
}

export default function HistoryScreen({ onOpen, onStart }) {
  const [items, setItems] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    api.history().then((d) => setItems(d.items)).catch((e) => setError(e.message));
  }, []);

  const remove = async (id) => {
    await api.removeHistory(id).catch(() => {});
    setItems((list) => list.filter((h) => h.id !== id));
  };

  return (
    <div className="container results">
      <header className="results__head">
        <div>
          <h1 className="title">지난 추천 기록</h1>
          <p className="lead">최근 30번의 추천을 보관해요. 누르면 그때 결과를 다시 볼 수 있어요.</p>
        </div>
      </header>
      {error && <p className="error">{error}</p>}
      {items && items.length === 0 && (
        <div className="empty">
          <p>아직 추천 기록이 없어요.</p>
          <button type="button" className="btn btn--primary" onClick={onStart}>
            첫 선물 고르기
          </button>
        </div>
      )}
      {items && items.length > 0 && (
        <ol className="history">
          {items.map((h) => (
            <li key={h.id} className="history__row">
              <button type="button" className="history__main" onClick={() => onOpen(h)}>
                <span className="history__date">{formatDate(h.createdAt)}</span>
                <span className="history__summary">{summary(h.criteria)}</span>
                <span className="history__items">
                  {h.items.slice(0, 3).map((i) => i.name).join(' · ')}
                  {h.items.length > 3 && ` 외 ${h.items.length - 3}개`}
                </span>
              </button>
              <span className="history__source">{h.source === 'ai' ? 'AI' : '기본'}</span>
              <button type="button" className="link history__remove" onClick={() => remove(h.id)}>
                삭제
              </button>
            </li>
          ))}
        </ol>
      )}
    </div>
  );
}
