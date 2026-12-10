// Flask API 호출. 세션 쿠키로 로그인 상태를 유지합니다.
export class ApiError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

async function request(path, { method = 'GET', body } = {}) {
  let res;
  try {
    res = await fetch(`/api${path}`, {
      method,
      credentials: 'same-origin',
      headers: body ? { 'Content-Type': 'application/json' } : undefined,
      body: body ? JSON.stringify(body) : undefined,
    });
  } catch {
    throw new ApiError(0, '서버에 연결할 수 없어요. 백엔드(python app.py)가 켜져 있는지 확인해 주세요.');
  }
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new ApiError(res.status, data.error || '요청을 처리하지 못했어요.');
  return data;
}

export const api = {
  status: () => request('/status'),
  me: () => request('/me'),
  register: (username, password) => request('/register', { method: 'POST', body: { username, password } }),
  login: (username, password) => request('/login', { method: 'POST', body: { username, password } }),
  logout: () => request('/logout', { method: 'POST' }),
  recommend: (criteria, exclude = []) => request('/recommend', { method: 'POST', body: { criteria, exclude } }),
  cardMessage: (gift, criteria, tone) => request('/card-message', { method: 'POST', body: { gift, criteria, tone } }),
  favorites: () => request('/favorites'),
  addFavorite: (item) => request('/favorites', { method: 'POST', body: { item } }),
  removeFavorite: (id) => request(`/favorites/${id}`, { method: 'DELETE' }),
  history: () => request('/history'),
  removeHistory: (id) => request(`/history/${id}`, { method: 'DELETE' }),
};
