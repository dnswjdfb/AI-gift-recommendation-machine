import { useEffect, useState } from 'react';
import { api } from '../api';
import OPTIONS from '../options';

/** 선물과 함께 넣을 카드 문구 만들기 */
export default function CardModal({ item, criteria, onClose }) {
  const [tone, setTone] = useState('warm');
  const [messages, setMessages] = useState(null);
  const [error, setError] = useState('');
  const [copied, setCopied] = useState(null);

  useEffect(() => {
    let alive = true;
    setMessages(null);
    setError('');
    api
      .cardMessage(item.name, criteria, tone)
      .then((d) => alive && setMessages(d.messages))
      .catch((e) => alive && setError(e.message));
    return () => {
      alive = false;
    };
  }, [item.name, criteria, tone]);

  useEffect(() => {
    const onKey = (e) => e.key === 'Escape' && onClose();
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onClose]);

  const copy = async (text, i) => {
    await navigator.clipboard?.writeText(text).catch(() => {});
    setCopied(i);
    setTimeout(() => setCopied(null), 1500);
  };

  return (
    <div className="modal" role="dialog" aria-modal="true" aria-label="카드 문구" onClick={onClose}>
      <div className="modal__card wrap-0" onClick={(e) => e.stopPropagation()}>
        <header className="modal__head">
          <div>
            <h2 className="modal__title">{item.name}에 넣을 한마디</h2>
          </div>
          <button type="button" className="link" onClick={onClose} aria-label="닫기">
            닫기
          </button>
        </header>
        <div className="seg">
          {OPTIONS.tones.map((t) => (
            <button key={t.key} type="button" aria-selected={tone === t.key} onClick={() => setTone(t.key)}>
              {t.label}
            </button>
          ))}
        </div>
        {error && <p className="error">{error}</p>}
        <ul className="messages">
          {messages === null && !error
            ? [0, 1, 2].map((i) => <li key={i} className="messages__skeleton" />)
            : messages?.map((m, i) => (
                <li key={i}>
                  <p>{m}</p>
                  <button type="button" className="link" onClick={() => copy(m, i)}>
                    {copied === i ? '복사됨' : '복사'}
                  </button>
                </li>
              ))}
        </ul>
      </div>
    </div>
  );
}
