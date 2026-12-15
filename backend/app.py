"""선물 추천 API 서버 (Flask)

실행: python app.py  → http://localhost:5000
화면(React)은 개발 중엔 Vite(5173)가 /api 를 이 서버로 넘겨주고,
빌드 후에는 frontend/dist 를 이 서버가 직접 서빙합니다.
"""
import os
import re
import secrets
from functools import wraps

from dotenv import load_dotenv

# override=True: 시스템 환경변수보다 backend/.env 값을 우선
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"), override=True)

from flask import Flask, jsonify, request, send_from_directory, session  # noqa: E402
from werkzeug.security import check_password_hash, generate_password_hash  # noqa: E402

import gemini  # noqa: E402
import shopping  # noqa: E402
import store  # noqa: E402
from criteria import LABELS, CriteriaError, parse  # noqa: E402
from recommender import card_messages, recommend  # noqa: E402

DIST = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend", "dist"))

app = Flask(__name__, static_folder=None)
app.json.ensure_ascii = False
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    MAX_CONTENT_LENGTH=64 * 1024,
)
app.secret_key = os.getenv("FLASK_SECRET_KEY")
if not app.secret_key:
    # 키가 없으면 실행할 때마다 새로 만들어 씀 (재시작하면 로그인이 풀림)
    app.secret_key = secrets.token_hex(32)
    print("[warn] FLASK_SECRET_KEY 가 없어 임시 키를 사용합니다.")

store.init()

USERNAME_RE = re.compile(r"^[A-Za-z0-9가-힣_]{2,20}$")


def fail(status, message):
    return jsonify(error=message), status


def body():
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}


def login_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            return fail(401, "로그인이 필요해요.")
        return view(*args, **kwargs)

    return wrapper


# ------------------------------------------------------------------ 상태
@app.get("/api/status")
def status():
    return jsonify(ai=gemini.available(), shopping=shopping.available(), model=gemini.model_name())


# ------------------------------------------------------------------ 회원
@app.get("/api/me")
def me():
    if not session.get("user_id"):
        return jsonify(user=None)
    return jsonify(user={"id": session["user_id"], "username": session["username"]})


@app.post("/api/register")
def register():
    data = body()
    username = str(data.get("username") or "").strip()
    password = str(data.get("password") or "")
    if not USERNAME_RE.match(username):
        return fail(400, "아이디는 2~20자의 한글, 영문, 숫자, _ 만 쓸 수 있어요.")
    if len(password) < 4 or len(password) > 64:
        return fail(400, "비밀번호는 4자 이상이어야 해요.")
    if store.get_user(username):
        return fail(409, "이미 있는 아이디예요.")
    user_id = store.create_user(username, generate_password_hash(password))
    session.clear()
    session.update(user_id=user_id, username=username)
    return jsonify(user={"id": user_id, "username": username}), 201


@app.post("/api/login")
def login():
    data = body()
    user = store.get_user(str(data.get("username") or "").strip())
    if not user or not check_password_hash(user["password_hash"], str(data.get("password") or "")):
        return fail(401, "아이디 또는 비밀번호가 맞지 않아요.")
    session.clear()
    session.update(user_id=user["id"], username=user["username"])
    return jsonify(user={"id": user["id"], "username": user["username"]})


@app.post("/api/logout")
def logout():
    session.clear()
    return jsonify(ok=True)


# ------------------------------------------------------------------ 추천
@app.post("/api/recommend")
@login_required
def api_recommend():
    data = body()
    try:
        criteria = parse(data.get("criteria"))
    except CriteriaError as e:
        return fail(400, str(e))
    items, source, notice = recommend(criteria, data.get("exclude") or [])
    if not items:
        return jsonify(items=[], source=source, notice="조건에 맞는 선물을 찾지 못했어요. 예산이나 조건을 넓혀 보세요.")
    shopping.attach(items, criteria)
    history_id = store.add_history(session["user_id"], criteria, items, source)
    return jsonify(items=items, source=source, notice=notice, historyId=history_id, criteria=criteria)


@app.post("/api/card-message")
@login_required
def api_card_message():
    data = body()
    tone = data.get("tone") if data.get("tone") in LABELS["tones"] else "warm"
    gift = str(data.get("gift") or "")[:40]
    criteria = data.get("criteria") if isinstance(data.get("criteria"), dict) else {}
    if not gift:
        return fail(400, "선물 이름이 필요해요.")
    messages, source = card_messages(gift, criteria, tone)
    return jsonify(messages=messages, source=source)


# ------------------------------------------------------------------ 보관함
ITEM_FIELDS = ("id", "name", "category", "priceMin", "priceMax", "keyword", "summary", "reasons", "searchUrl", "products")


@app.get("/api/favorites")
@login_required
def favorites():
    return jsonify(items=store.list_favorites(session["user_id"]))


@app.post("/api/favorites")
@login_required
def add_favorite():
    item = body().get("item")
    if not isinstance(item, dict) or not item.get("name"):
        return fail(400, "저장할 선물 정보가 없어요.")
    clean = {k: item.get(k) for k in ITEM_FIELDS}
    clean["name"] = str(clean["name"])[:40]
    fav_id = store.add_favorite(session["user_id"], clean)
    return jsonify(id=fav_id), 201


@app.delete("/api/favorites/<int:fav_id>")
@login_required
def remove_favorite(fav_id):
    if not store.remove_favorite(session["user_id"], fav_id):
        return fail(404, "보관함에 없는 선물이에요.")
    return jsonify(ok=True)


# ------------------------------------------------------------------ 기록
@app.get("/api/history")
@login_required
def history():
    return jsonify(items=store.list_history(session["user_id"]))


@app.delete("/api/history/<int:history_id>")
@login_required
def remove_history(history_id):
    if not store.remove_history(session["user_id"], history_id):
        return fail(404, "없는 기록이에요.")
    return jsonify(ok=True)


# ------------------------------------------------------------------ 화면 (빌드 결과)
@app.errorhandler(404)
def not_found(e):
    if request.path.startswith("/api/"):
        return fail(404, "없는 API 예요.")
    return e


@app.get("/")
@app.get("/<path:path>")
def frontend(path=""):
    if path.startswith("api/"):
        return fail(404, "없는 API 예요.")
    if not os.path.isdir(DIST):
        return "화면이 아직 빌드되지 않았어요. frontend 폴더에서 npm run build 를 실행하거나 npm run dev 로 띄워 주세요.", 404
    if path and os.path.isfile(os.path.join(DIST, path)):
        return send_from_directory(DIST, path)
    return send_from_directory(DIST, "index.html")


if __name__ == "__main__":
    # load_dotenv=False: Flask 가 상위 폴더의 다른 .env 를 자동으로 읽지 않도록 (backend/.env 만 사용)
    app.run(port=int(os.getenv("PORT", 5000)), debug=os.getenv("FLASK_DEBUG") == "1", load_dotenv=False)
