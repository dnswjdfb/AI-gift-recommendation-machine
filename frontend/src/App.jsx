import { useCallback, useEffect, useState } from 'react';
import { api } from './api';
import { EMPTY_CRITERIA } from './options';
import Header from './components/Header';
import AuthScreen from './components/AuthScreen';
import FormScreen from './components/FormScreen';
import ResultScreen from './components/ResultScreen';
import FavoritesScreen from './components/FavoritesScreen';
import HistoryScreen from './components/HistoryScreen';
import CardModal from './components/CardModal';

const SAVED = 'gift-note:criteria';
const loadCriteria = () => {
  try {
    return { ...EMPTY_CRITERIA, ...JSON.parse(localStorage.getItem(SAVED)) };
  } catch {
    return EMPTY_CRITERIA;
  }
};

// 화면 흐름: auth → form(조건 고르기) → results → (favorites / history)
export default function App() {
  const [user, setUser] = useState(undefined); // undefined = 확인 중
  const [status, setStatus] = useState(null);
  const [screen, setScreen] = useState('form');
  const [criteria, setCriteria] = useState(loadCriteria);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [favorites, setFavorites] = useState([]);
  const [card, setCard] = useState(null); // 카드 문구 모달 대상

  useEffect(() => {
    api.me().then((d) => setUser(d.user)).catch(() => setUser(null));
    api.status().then(setStatus).catch(() => {});
  }, []);

  useEffect(() => {
    if (user) api.favorites().then((d) => setFavorites(d.items)).catch(() => {});
    else setFavorites([]);
  }, [user]);

  const go = useCallback((s) => {
    setScreen(s);
    window.scrollTo({ top: 0 });
  }, []);

  const handleAuthError = (e) => {
    if (e.status === 401) setUser(null);
    setError(e.message);
  };

  const run = async (c, exclude = []) => {
    go('results');
    setLoading(true);
    setError('');
    try {
      const data = await api.recommend(c, exclude);
      setResult({ ...data, criteria: c, seen: [...exclude, ...data.items.map((i) => i.name)] });
    } catch (e) {
      handleAuthError(e);
    } finally {
      setLoading(false);
    }
  };

  const submit = (c) => {
    setCriteria(c);
    localStorage.setItem(SAVED, JSON.stringify(c));
    run(c);
  };

  // 같은 조건으로 이미 본 것 빼고 더 보기
  const more = () => run(result.criteria, result.seen);

  // 예산을 낮춰서 다시
  const cheaper = () => {
    const max = Math.max(10000, Math.round((result.criteria.budgetMax * 0.6) / 5000) * 5000);
    const c = { ...result.criteria, budgetMin: 0, budgetMax: max };
    setCriteria(c);
    run(c);
  };

  const isFavorite = (item) => favorites.some((f) => f.name === item.name);

  const toggleFavorite = async (item) => {
    const saved = favorites.find((f) => f.name === item.name);
    try {
      if (saved) {
        await api.removeFavorite(saved.id);
        setFavorites((f) => f.filter((x) => x.id !== saved.id));
      } else {
        const { id } = await api.addFavorite(item);
        setFavorites((f) => [{ ...item, id }, ...f]);
      }
    } catch (e) {
      handleAuthError(e);
    }
  };

  const openHistory = (h) => {
    setCriteria(h.criteria);
    setResult({ items: h.items, source: h.source, notice: null, criteria: h.criteria, seen: h.items.map((i) => i.name) });
    setError('');
    go('results');
  };

  const logout = async () => {
    await api.logout().catch(() => {});
    setUser(null);
    setResult(null);
    setScreen('form');
  };

  if (user === undefined) return <div className="boot" />;
  if (!user) return <AuthScreen onLogin={setUser} />;

  return (
    <div className="app">
      <Header
        user={user}
        screen={screen}
        favoriteCount={favorites.length}
        onNavigate={go}
        onLogout={logout}
      />
      <main className="main">
        {screen === 'form' && <FormScreen initial={criteria} status={status} onSubmit={submit} />}
        {screen === 'results' && (
          <ResultScreen
            result={result}
            loading={loading}
            error={error}
            isFavorite={isFavorite}
            onFavorite={toggleFavorite}
            onCard={(item) => setCard({ item, criteria: result.criteria })}
            onMore={more}
            onCheaper={cheaper}
            onEdit={() => go('form')}
          />
        )}
        {screen === 'favorites' && (
          <FavoritesScreen
            items={favorites}
            onFavorite={toggleFavorite}
            onCard={(item) => setCard({ item, criteria })}
            onStart={() => go('form')}
          />
        )}
        {screen === 'history' && <HistoryScreen onOpen={openHistory} onStart={() => go('form')} />}
      </main>
      <footer className="footer">
        <div className="container">
          기프트 노트 · 추천은 참고용이에요. 가격과 재고는 쇼핑몰에서 꼭 확인해 주세요.
          {status && (
            <span className="footer__status">
              {status.ai ? `AI 추천 사용 중 (${status.model})` : 'AI 키 없음 · 기본 추천 목록 사용 중'}
              {' · '}
              {status.shopping ? '네이버 쇼핑 연결됨' : '쇼핑 검색 링크만 제공'}
            </span>
          )}
        </div>
      </footer>
      {card && <CardModal item={card.item} criteria={card.criteria} onClose={() => setCard(null)} />}
    </div>
  );
}
