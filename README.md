# 기프트 노트 — AI 선물 추천

받는 사람, 상황, 예산, 취향을 메모하듯 고르면 선물을 추천하고 **왜 어울리는지 조건별 이유**를 함께 보여 주는 서비스입니다.

- 프론트엔드: React + Vite (반응형)
- 백엔드: Flask + SQLite
- AI: Google Gemini (키가 없으면 규칙 기반 추천으로 동작)
- 실제 상품: 네이버 쇼핑 검색 API (키가 없으면 검색 링크로 대체)

## 실행

```bash
# 1) 백엔드
cd backend
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env          # 값 채우기 (비워 둬도 실행됨)
python app.py                   # http://localhost:5000

# 2) 프론트엔드 (다른 터미널)
cd frontend
npm install
npm run dev                     # http://localhost:5173 (API 는 5000 으로 자동 연결)
```

`npm run build` 후에는 `python app.py` 하나로 http://localhost:5000 에서 화면까지 열립니다.

## 환경 변수 (`backend/.env`)

| 이름 | 설명 | 없을 때 |
|---|---|---|
| `FLASK_SECRET_KEY` | 세션 암호화 키 | 실행할 때마다 임시 키 (재시작하면 로그아웃) |
| `GEMINI_API_KEY` | Google AI Studio 키 | 기본 추천 목록(규칙 기반)으로 추천 |
| `GEMINI_MODEL` | 사용할 모델 | `gemini-2.5-flash` |
| `NAVER_CLIENT_ID` / `NAVER_CLIENT_SECRET` | 네이버 검색 API 키 | 상품 대신 네이버 쇼핑 검색 링크 |

> `.env` 는 `.gitignore` 에 들어 있습니다. 키는 코드에 직접 쓰지 마세요.

## 추천 기준

입력은 정해진 선택지로 받습니다 (`shared/options.json`, 화면과 서버가 같은 파일 사용).

| 조건 | 예시 | 필수 |
|---|---|---|
| 받는 사람 | 부모님, 연인·배우자, 친구, 동료·상사 … + 나이대, 성별 | ✓ |
| 상황 | 생일, 기념일, 감사, 합격·승진, 집들이, 명절, 위로 … | ✓ |
| 예산 | 최소~최대 금액 | ✓ |
| 관심사 | 요리, 커피, 운동, 캠핑, 게임 … (최대 5개) | |
| 선물 스타일 | 실용적인, 감성적인, 경험·체험, 소모품 | |
| 피하고 싶은 것 / 메모 | 자유 입력 | |

**AI 추천** (`backend/recommender.py`)
- 조건을 구조화해서 전달하고, 답은 JSON 으로만 받습니다.
- 예산을 벗어나거나 형식이 틀린 추천은 서버에서 버립니다.
- 각 추천에는 어떤 조건(관계·상황·취향·스타일·나이)에 맞는지 근거가 붙습니다.

**기본 추천** (AI 키가 없거나 AI 호출이 실패할 때)
- `backend/catalog.py` 의 선물 63개를 조건별로 점수를 매겨 고릅니다.
- 점수: 관심사 일치 +4(개당), 관계 +3, 상황 +2, 스타일 +2, 나이 +1.
- 예산 밖, 성별 불일치, '피하고 싶은 것'에 걸리는 선물은 제외합니다.

**실제 상품 연결** (`backend/shopping.py`)
- AI 가 지어낸 가격 대신, 추천 검색어로 네이버 쇼핑을 조회해 예산 안의 실제 상품(사진·가격·링크)을 보여 줍니다.

## 기능

- 회원가입 / 로그인 (비밀번호 해시 저장)
- 조건 고르기 — 고른 내용이 오른쪽 선물 태그 메모에 바로 적힘
- 추천 결과 — 선물마다 조건별 이유, 예상 가격, 쇼핑 링크
- 다른 선물 더 보기 (이미 본 것 제외) / 예산 낮춰서 다시
- 보관함 (담기·빼기)
- 추천 기록 (최근 30건, 다시 열기)
- 카드 문구 만들기 (따뜻하게 / 담백하게 / 유쾌하게, 복사)

## 구조

```
shared/options.json     # 선택지 (화면·서버 공용)
backend/
  app.py                # API 라우트, 빌드된 화면 서빙
  criteria.py           # 입력 검증
  recommender.py        # AI 추천 + 기본 추천 + 카드 문구
  gemini.py             # Gemini 호출
  shopping.py           # 네이버 쇼핑 검색
  catalog.py            # 기본 추천용 선물 목록
  store.py              # SQLite (users, favorites, history)
frontend/src/
  App.jsx, api.js, options.js
  components/           # 화면 컴포넌트
```

## API

| 메서드 | 경로 | 설명 |
|---|---|---|
| GET | `/api/status` | AI·쇼핑 연결 여부 |
| GET | `/api/me` | 로그인 정보 |
| POST | `/api/register`, `/api/login`, `/api/logout` | 회원 |
| POST | `/api/recommend` | `{criteria, exclude}` → 추천 목록 |
| POST | `/api/card-message` | `{gift, criteria, tone}` → 카드 문구 3개 |
| GET/POST | `/api/favorites` | 보관함 조회 / 담기 |
| DELETE | `/api/favorites/<id>` | 보관함에서 빼기 |
| GET | `/api/history` | 추천 기록 |
| DELETE | `/api/history/<id>` | 기록 삭제 |

## 이전 버전에서 고친 것

- 코드와 `.env` 에 들어 있던 API 키 제거 → 환경 변수로만 읽도록 변경
- 화면은 JSON, 서버는 form 으로 읽어서 채팅 추천이 항상 실패하던 문제
- 응답 필드 이름 불일치 (`response` ↔ `message`)
- 없는 라우트 (`/register`, `/favorites`, `/api/favorite_toggle`)
- 비밀번호 확인 없이 아이디만으로 로그인되던 문제, 비밀번호 평문 저장
- AI 응답을 `innerHTML` 로 넣던 XSS 위험
- `requirements.txt` 에 실제로 쓰는 `google-genai` 가 없고 쓰지 않는 패키지(torch 등)가 들어 있던 문제
- 존재하지 않는 대체 모델(`gemini-2.0-mini`)과 동작하지 않던 429 감지
