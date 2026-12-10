"""선물 추천.

1) AI 키가 있으면 Gemini 에게 조건을 구조화해서 주고 JSON 으로 받습니다.
2) 키가 없거나 AI 가 실패하면 catalog.py 의 기본 목록을 규칙으로 점수 매겨 고릅니다.

어느 쪽이든 결과 형식은 같고, 추천마다 '어떤 조건에 맞는지(reasons)'를 함께 돌려줍니다.
"""
import hashlib
import random
import traceback

import gemini
from catalog import CATALOG
from criteria import LABELS, describe, won

COUNT = 6
REASON_TAGS = {
    "budget": "예산",
    "relation": "관계",
    "occasion": "상황",
    "interest": "취향",
    "style": "스타일",
    "age": "나이",
}


def _id(name):
    return hashlib.md5(name.encode("utf-8")).hexdigest()[:10]


def _budget_reason(lo, hi, c):
    price = won(hi) if lo == hi else f"{won(lo)}~{won(hi)}"
    return {"tag": "budget", "text": f"{price}, 예산 {won(c['budgetMax'])} 안"}


# ---------------------------------------------------------------- AI 추천
SYSTEM = """당신은 한국에서 선물을 골라 주는 큐레이터입니다.
사용자가 준 조건(받는 사람, 상황, 예산, 관심사, 스타일, 피할 것)을 근거로 선물을 추천합니다.

규칙:
- 한국 온라인 쇼핑몰에서 실제로 살 수 있는 '상품 종류'를 추천합니다. 존재하지 않는 브랜드나 모델명을 지어내지 마세요.
- 가격 범위(priceMin~priceMax, 원)는 반드시 예산 안에 있어야 합니다.
- '피하고 싶은 것'과 관련된 선물은 절대 추천하지 마세요.
- 이미 보여 준 선물(exclude)과 같거나 비슷한 것은 다시 추천하지 마세요.
- 서로 다른 분류에서 다양하게 고르세요.
- reasons 에는 이 선물이 사용자의 어떤 조건에 맞는지 2~3개를 적습니다.
  tag 는 relation, occasion, interest, style, age 중 하나, text 는 30자 이내 한국어.
- keyword 는 네이버 쇼핑에서 검색할 짧은 검색어입니다.

JSON 형식:
{"items":[{"name":"선물 이름","category":"분류(6자 이내)","priceMin":30000,"priceMax":50000,
"keyword":"검색어","summary":"한 줄 설명(40자 이내)","reasons":[{"tag":"interest","text":"..."}]}]}"""


def _clip(value, limit):
    return str(value or "").strip()[:limit]


def _normalize_ai(raw, c, exclude):
    out = []
    for it in (raw or {}).get("items", []):
        try:
            name = _clip(it.get("name"), 40)
            lo, hi = int(it.get("priceMin") or 0), int(it.get("priceMax") or 0)
        except (TypeError, ValueError):
            continue
        if not name or name in exclude or hi <= 0:
            continue
        lo, hi = min(lo, hi), max(lo, hi)
        if lo > c["budgetMax"] or hi < c["budgetMin"] * 0.8:
            continue  # 예산을 벗어난 추천은 버림
        hi = min(hi, c["budgetMax"])
        reasons = [
            {"tag": r.get("tag"), "text": _clip(r.get("text"), 40)}
            for r in it.get("reasons", [])
            if isinstance(r, dict) and r.get("tag") in REASON_TAGS and r.get("text")
        ][:3]
        out.append(
            {
                "id": _id(name),
                "name": name,
                "category": _clip(it.get("category"), 8) or "선물",
                "priceMin": lo,
                "priceMax": hi,
                "keyword": _clip(it.get("keyword"), 40) or name,
                "summary": _clip(it.get("summary"), 60),
                "reasons": [_budget_reason(lo, hi, c)] + reasons,
            }
        )
    return out[:COUNT]


def _ai(c, exclude):
    prompt = describe(c) + f"\n\n선물 {COUNT}개를 추천해 주세요."
    if exclude:
        prompt += "\n\nexclude (이미 보여 줌): " + ", ".join(exclude)
    items = _normalize_ai(gemini.generate_json(SYSTEM, prompt), c, set(exclude))
    if len(items) < 3:
        raise ValueError(f"AI 추천이 너무 적음 ({len(items)}개)")
    return items


# ---------------------------------------------------------------- 규칙 기반 추천
def _rule(c, exclude):
    avoid_words = [w for w in c["avoid"].replace(",", " ").split() if len(w) >= 2]
    scored = []
    for g in CATALOG:
        lo, hi = g["price"]
        text = g["name"] + g["category"] + g["keyword"]
        if g["name"] in exclude or any(w in text for w in avoid_words):
            continue
        if lo > c["budgetMax"] or hi < c["budgetMin"]:
            continue
        if c["gender"] != "any" and g["gender"] not in ("any", c["gender"]):
            continue

        score, reasons = 0.0, []
        if c["relation"] in g["relations"]:
            score += 3
            reasons.append({"tag": "relation", "text": f"{LABELS['relations'][c['relation']]} 선물로 잘 맞아요"})
        if c["occasion"] in g["occasions"]:
            score += 2
            reasons.append({"tag": "occasion", "text": f"{LABELS['occasions'][c['occasion']]}에 어울려요"})
        hit = [k for k in c["interests"] if k in g["interests"]]
        if hit:
            score += 4 * len(hit)
            reasons.append({"tag": "interest", "text": "·".join(LABELS["interests"][k] for k in hit) + " 좋아하는 분께"})
        style = [k for k in c["styles"] if k in g["styles"]]
        if style:
            score += 2
            reasons.append({"tag": "style", "text": f"{LABELS['styles'][style[0]]} 선물"})
        if c["age"] and c["age"] in g["ages"]:
            score += 1
            reasons.append({"tag": "age", "text": f"{LABELS['ages'][c['age']]}에게 인기"})
        # 관심사를 골랐는데 하나도 안 맞으면 뒤로
        if c["interests"] and not hit:
            score -= 3
        if score <= 0:
            continue
        scored.append((score + random.random() * 0.8, g, reasons))

    scored.sort(key=lambda s: s[0], reverse=True)
    out = []
    for _, g, reasons in scored[:COUNT]:
        lo, hi = g["price"]
        hi = min(hi, c["budgetMax"])
        out.append(
            {
                "id": _id(g["name"]),
                "name": g["name"],
                "category": g["category"],
                "priceMin": lo,
                "priceMax": hi,
                "keyword": g["keyword"],
                "summary": g["desc"],
                "reasons": [_budget_reason(lo, hi, c)] + reasons[:3],
            }
        )
    return out


def recommend(c, exclude=()):
    """→ (items, source, notice)"""
    exclude = [e for e in exclude if isinstance(e, str)][:30]
    if gemini.available():
        try:
            return _ai(c, exclude), "ai", None
        except Exception as e:
            print(f"[recommend] AI 실패, 기본 추천으로 전환: {type(e).__name__}: {e}")
            traceback.print_exc(limit=1)
            notice = "AI 응답이 원활하지 않아 기본 추천 목록에서 골랐어요."
    else:
        notice = "AI 키가 설정되지 않아 기본 추천 목록에서 골랐어요."
    return _rule(c, exclude), "rule", notice


# ---------------------------------------------------------------- 카드 문구
TONE_GUIDE = {"warm": "따뜻하고 다정하게", "plain": "담백하고 짧게", "fun": "가볍고 유쾌하게"}

# AI 없이 쓸 때: 상황별 인사 + 말투별 문장
GREETING = {
    "birthday": "생일 축하해요",
    "anniversary": "우리 기념일 축하해요",
    "thanks": "늘 고마워요",
    "congrats": "정말 축하해요",
    "housewarming": "새 집으로 이사한 거 축하해요",
    "holiday": "따뜻한 연휴 보내세요",
    "cheer": "요즘 많이 힘들었죠, 늘 응원해요",
    "casual": "그냥 생각나서 보내요",
}
TEMPLATES = {
    "warm": [
        "{greet}. 작은 선물이지만 마음은 크게 담았어요.",
        "{greet}. 이 선물을 볼 때마다 제 마음도 같이 떠올려 주세요.",
        "{greet}. 곁에 있어 줘서 고맙고, 앞으로도 잘 부탁해요.",
    ],
    "plain": [
        "{greet}. 잘 써 주세요.",
        "{greet}. 고민해서 골랐어요.",
        "{greet}. 마음에 들면 좋겠어요.",
    ],
    "fun": [
        "{greet}! 선물 도착했습니다. 반품은 안 돼요 :)",
        "{greet}! 이거 고르느라 진짜 오래 걸렸어요. 감동할 준비 됐죠?",
        "{greet}! 선물은 거들 뿐, 마음이 진짜예요.",
    ],
}


def card_messages(gift, c, tone):
    rel = LABELS["relations"].get(c.get("relation"), "")
    occ = LABELS["occasions"].get(c.get("occasion"), "특별한 날")
    if gemini.available():
        try:
            data = gemini.generate_json(
                "선물에 함께 넣을 손글씨 카드 문구를 쓰는 작가입니다. 과장하지 않고 자연스러운 한국어로 씁니다.",
                f"받는 사람: {rel}\n상황: {occ}\n선물: {gift}\n말투: {TONE_GUIDE[tone]}\n\n"
                '각각 60자 이내 카드 문구 3개를 {"messages":["...","...","..."]} 형식으로 주세요.',
                temperature=1.0,
            )
            messages = [_clip(m, 80) for m in data.get("messages", []) if m][:3]
            if messages:
                return messages, "ai"
        except Exception as e:
            print(f"[card] AI 실패: {type(e).__name__}: {e}")
    greet = GREETING.get(c.get("occasion"), "늘 고마워요")
    return [t.format(greet=greet) for t in TEMPLATES[tone]], "rule"
