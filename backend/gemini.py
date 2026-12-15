"""Gemini 호출 래퍼. 키는 .env 의 GEMINI_API_KEY 에서만 읽습니다 (코드에 직접 쓰지 않기)."""
import json
import os

try:
    from google import genai
    from google.genai import types
except ImportError:  # 패키지가 없으면 AI 없이 동작
    genai = None

DEFAULT_MODEL = "gemini-2.5-flash"
_client = None


def available():
    return bool(genai and os.getenv("GEMINI_API_KEY"))


def model_name():
    return os.getenv("GEMINI_MODEL") or DEFAULT_MODEL


def _get_client():
    global _client
    if _client is None:
        _client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY"),
            http_options=types.HttpOptions(timeout=30_000),
        )
    return _client


def generate_json(system, prompt, temperature=0.8):
    """JSON 으로만 답하게 해서 파싱까지 해 돌려줌. 실패하면 예외"""
    response = _get_client().models.generate_content(
        model=model_name(),
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system,
            response_mime_type="application/json",
            temperature=temperature,
        ),
    )
    return json.loads(response.text)
