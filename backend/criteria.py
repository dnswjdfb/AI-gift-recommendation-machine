"""추천 조건 검증. 화면과 같은 shared/options.json 을 기준으로 허용된 값만 받습니다."""
import json
import os

_PATH = os.path.join(os.path.dirname(__file__), "..", "shared", "options.json")
with open(_PATH, encoding="utf-8") as f:
    OPTIONS = json.load(f)

LABELS = {group: {o["key"]: o["label"] for o in items if "key" in o} for group, items in OPTIONS.items()}
MAX_BUDGET = 3_000_000


class CriteriaError(ValueError):
    pass


def _one(data, field, group, required=True, default=None):
    value = data.get(field) or default
    if value is None and not required:
        return None
    if value not in LABELS[group]:
        raise CriteriaError(f"'{field}' 값이 올바르지 않아요.")
    return value


def _many(data, field, group, limit):
    values = data.get(field) or []
    if not isinstance(values, list) or len(values) > limit:
        raise CriteriaError(f"'{field}' 는 최대 {limit}개까지 고를 수 있어요.")
    if any(v not in LABELS[group] for v in values):
        raise CriteriaError(f"'{field}' 에 알 수 없는 값이 있어요.")
    return list(dict.fromkeys(values))


def _text(data, field, limit):
    value = str(data.get(field) or "").strip()
    return value[:limit]


def parse(data):
    """요청 JSON → 검증된 조건 dict"""
    if not isinstance(data, dict):
        raise CriteriaError("조건 형식이 올바르지 않아요.")
    try:
        budget_min = int(data.get("budgetMin") or 0)
        budget_max = int(data.get("budgetMax") or 0)
    except (TypeError, ValueError):
        raise CriteriaError("예산은 숫자로 입력해 주세요.")
    if budget_max <= 0 or budget_min < 0 or budget_min > budget_max or budget_max > MAX_BUDGET:
        raise CriteriaError("예산 범위를 확인해 주세요.")
    return {
        "relation": _one(data, "relation", "relations"),
        "gender": _one(data, "gender", "genders", default="any"),
        "age": _one(data, "age", "ages", required=False),
        "occasion": _one(data, "occasion", "occasions"),
        "budgetMin": budget_min,
        "budgetMax": budget_max,
        "interests": _many(data, "interests", "interests", 5),
        "styles": _many(data, "styles", "styles", 4),
        "avoid": _text(data, "avoid", 100),
        "note": _text(data, "note", 200),
    }


def won(n):
    if n >= 10000 and n % 10000 == 0:
        return f"{n // 10000:,}만원"
    return f"{n:,}원"


def describe(c):
    """AI 프롬프트용 한국어 설명"""
    lines = [
        f"- 받는 사람: {LABELS['relations'][c['relation']]}"
        + (f", {LABELS['ages'][c['age']]}" if c["age"] else "")
        + (f", {LABELS['genders'][c['gender']]}" if c["gender"] != "any" else ""),
        f"- 상황: {LABELS['occasions'][c['occasion']]}",
        f"- 예산: {won(c['budgetMin'])} ~ {won(c['budgetMax'])}",
    ]
    if c["interests"]:
        lines.append("- 관심사: " + ", ".join(LABELS["interests"][k] for k in c["interests"]))
    if c["styles"]:
        lines.append("- 원하는 선물 스타일: " + ", ".join(LABELS["styles"][k] for k in c["styles"]))
    if c["avoid"]:
        lines.append(f"- 피하고 싶은 것: {c['avoid']}")
    if c["note"]:
        lines.append(f"- 추가 메모: {c['note']}")
    return "\n".join(lines)
