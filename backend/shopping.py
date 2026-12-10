"""실제 상품 연결 — 네이버 쇼핑 검색 API.

키(NAVER_CLIENT_ID / NAVER_CLIENT_SECRET)가 없으면 검색 링크만 돌려줍니다.
AI가 지어낸 가격 대신, 예산 안에 있는 실제 판매 상품을 보여 주기 위한 모듈입니다.
"""
import html
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import requests

API_URL = "https://openapi.naver.com/v1/search/shop.json"
_cache = {}  # query -> (저장 시각, 결과)
CACHE_SECONDS = 600


def available():
    return bool(os.getenv("NAVER_CLIENT_ID") and os.getenv("NAVER_CLIENT_SECRET"))


def search_url(keyword):
    return f"https://search.shopping.naver.com/search/all?query={quote(keyword)}"


def _clean(title):
    return html.unescape(re.sub(r"<[^>]+>", "", title))


def _search(keyword):
    hit = _cache.get(keyword)
    if hit and time.time() - hit[0] < CACHE_SECONDS:
        return hit[1]
    res = requests.get(
        API_URL,
        params={"query": keyword, "display": 20, "sort": "sim"},
        headers={
            "X-Naver-Client-Id": os.getenv("NAVER_CLIENT_ID"),
            "X-Naver-Client-Secret": os.getenv("NAVER_CLIENT_SECRET"),
        },
        timeout=5,
    )
    res.raise_for_status()
    items = [
        {
            "title": _clean(i["title"]),
            "price": int(i["lprice"] or 0),
            "image": i.get("image"),
            "link": i.get("link"),
            "mall": i.get("mallName"),
        }
        for i in res.json().get("items", [])
    ]
    _cache[keyword] = (time.time(), items)
    return items


def products_for(keyword, budget_min, budget_max, limit=3):
    """예산 안의 실제 상품 최대 limit개. 실패하면 빈 목록"""
    if not available():
        return []
    try:
        items = _search(keyword)
    except Exception as e:  # 네트워크·인증 오류는 추천 자체를 막지 않음
        print(f"[shopping] {keyword}: {type(e).__name__} {e}")
        return []
    low = int(budget_min * 0.8)
    return [i for i in items if i["price"] and low <= i["price"] <= budget_max][:limit]


def attach(items, criteria):
    """추천 목록 각각에 검색 링크와 실제 상품을 붙임 (동시에 조회)"""
    for item in items:
        item["searchUrl"] = search_url(item["keyword"])
        item["products"] = []
    if not available():
        return items
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = pool.map(
            lambda it: products_for(it["keyword"], criteria["budgetMin"], criteria["budgetMax"]), items
        )
        for item, products in zip(items, results):
            item["products"] = products
    return items
