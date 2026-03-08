# app.py
from flask import Flask, render_template, request, session, redirect, url_for
import time
from google import genai
from google.genai import errors

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Gemini API Key 설정
API_KEY = "AIzaSyD65UePy7UZVPjz_U3ILPT5WFEzAXIF6ew"
client = genai.Client(api_key=API_KEY)

# 시스템 지침
SYSTEM_INSTRUCTION = (
    "당신은 선물 추천 전문가입니다. 사용자가 '아빠생신', '향수 2만원'처럼 "
    "띄어쓰기가 없거나 단어만 던져도 선물 추천 맥락임을 이해하고 즉시 추천을 시작하세요. "
    "추천 시 반드시 '1. [브랜드] 상품명 - 가격 - 이유' 형식을 지켜 3개를 추천하세요."
)

# 안전한 AI 호출 함수
def safe_generate(prompt, model_prefer="gemini-2.0-flash"):
    try:
        # 모델 요청
        response = client.models.generate_content(
            model=model_prefer,
            contents=SYSTEM_INSTRUCTION + "\n\n" + prompt
        )
        return [line.strip() for line in response.text.split("\n") if line.strip()]

    except errors.ClientError as e:  # ← 수정된 부분
        # quota 초과 (429)일 경우
        if getattr(e, "status_code", None) == 429:
            print("Quota exceeded! 자동 대체 모델 사용 or 잠시 대기")
            # 작은 모델로 재시도
            try:
                response = client.models.generate_content(
                    model="gemini-2.0-mini",
                    contents=SYSTEM_INSTRUCTION + "\n\n" + prompt
                )
                return [line.strip() for line in response.text.split("\n") if line.strip()]
            except Exception:
                return ["AI 서비스가 잠시 지연되고 있습니다. 잠시 후 다시 시도해 주세요."]
        else:
            print(f"AI Error: {e}")
            return ["AI 서비스가 잠시 지연되고 있습니다. 잠시 후 다시 시도해 주세요."]

# 홈페이지
@app.route("/")
def home():
    return render_template("index.html")

# 챗 페이지
@app.route("/chat")
def chat():
    if not session.get("username"):
        return redirect(url_for("home"))
    return render_template("chat.html")

# 챗 API
@app.route("/api/chat", methods=["POST"])
def api_chat():
    message = request.form.get("message")
    category = {
        "gender": request.form.get("gender"),
        "age": request.form.get("age"),
        "price": request.form.get("price")
    }
    prompt = f'사용자 질문: "{message}"\n카테고리: {category}'
    gifts = safe_generate(prompt)
    return {"response": gifts}

# 로그인/회원가입 간단 예시
@app.route("/login", methods=["POST"])
def login():
    session["username"] = request.form.get("username")
    return redirect(url_for("home"))

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)