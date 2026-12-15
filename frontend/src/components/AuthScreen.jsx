import { useState } from 'react';
import { api } from '../api';
import { Bow } from './Icons';

export default function AuthScreen({ onLogin }) {
  const [mode, setMode] = useState('login');
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  const submit = async (e) => {
    e.preventDefault();
    setBusy(true);
    setError('');
    try {
      const fn = mode === 'login' ? api.login : api.register;
      const { user } = await fn(username.trim(), password);
      onLogin(user);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="auth">
      {/* 포장지로 감싼 왼쪽 패널 — 가로·세로 리본과 매듭 */}
      <section className="auth__wrap">
        <span className="auth__ribbon auth__ribbon--v" aria-hidden="true" />
        <span className="auth__ribbon auth__ribbon--h" aria-hidden="true" />
        <Bow className="auth__bow" color="var(--yellow)" />
        <div className="auth__copy">
          <p className="auth__brand">기프트 노트</p>
          <h1 className="auth__title">
            고민은 줄이고,
            <br />
            마음은 그대로.
          </h1>
          <p className="auth__lead">누구에게, 어떤 날, 얼마 정도. 몇 가지만 알려 주면 그 사람에게 어울리는 선물을 이유와 함께 골라 드려요.</p>
        </div>
      </section>

      <section className="auth__card">
        <div className="seg" role="tablist">
          {[
            ['login', '로그인'],
            ['register', '회원가입'],
          ].map(([key, text]) => (
            <button
              key={key}
              type="button"
              role="tab"
              aria-selected={mode === key}
              onClick={() => {
                setMode(key);
                setError('');
              }}
            >
              {text}
            </button>
          ))}
        </div>
        <form className="form" onSubmit={submit}>
          <label className="field">
            <span>아이디</span>
            <input value={username} onChange={(e) => setUsername(e.target.value)} autoComplete="username" required />
          </label>
          <label className="field">
            <span>비밀번호</span>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              autoComplete={mode === 'login' ? 'current-password' : 'new-password'}
              required
            />
          </label>
          {mode === 'register' && <p className="hint">아이디 2~20자 (한글·영문·숫자·_), 비밀번호 4자 이상</p>}
          {error && <p className="error">{error}</p>}
          <button type="submit" className="btn btn--primary btn--block" disabled={busy}>
            {busy ? '잠시만요…' : mode === 'login' ? '로그인' : '가입하고 시작하기'}
          </button>
        </form>
      </section>
    </div>
  );
}
