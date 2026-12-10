import { Bow } from './Icons';

const NAV = [
  { key: 'form', label: '선물 고르기', match: ['form', 'results'] },
  { key: 'favorites', label: '보관함' },
  { key: 'history', label: '기록' },
];

export default function Header({ user, screen, favoriteCount, onNavigate, onLogout }) {
  return (
    <header className="header">
      <div className="container header__inner">
        <button type="button" className="logo" onClick={() => onNavigate('form')}>
          <Bow className="logo__bow" color="var(--red)" />
          <span>기프트 노트</span>
        </button>
        <nav className="nav">
          {NAV.map((n) => (
            <button
              key={n.key}
              type="button"
              className={(n.match ?? [n.key]).includes(screen) ? 'is-active' : ''}
              onClick={() => onNavigate(n.key)}
            >
              {n.label}
              {n.key === 'favorites' && favoriteCount > 0 && <span className="nav__count">{favoriteCount}</span>}
            </button>
          ))}
        </nav>
        <div className="header__user">
          <span className="header__name">{user.username}님</span>
          <button type="button" className="link" onClick={onLogout}>
            로그아웃
          </button>
        </div>
      </div>
    </header>
  );
}
