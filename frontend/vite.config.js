import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    // API 는 Flask(5000)로 넘김 — 쿠키(세션)가 같은 주소로 동작하도록
    proxy: { '/api': 'http://localhost:5000' },
    // ../shared/options.json 을 백엔드와 같이 쓰기 위해 상위 폴더 접근 허용
    fs: { allow: ['..'] },
  },
});
