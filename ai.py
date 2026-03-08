from google import genai

class GiftAI:
    def __init__(self):
        self.API_KEY = "AIzaSyD65UePy7UZVPjz_U3ILPT5WFEzAXIF6ew"
        self.client = genai.Client(api_key=self.API_KEY)

        self.system_instruction = (
            "당신은 선물 추천 전문가입니다. 사용자가 '아빠생신', '향수 2만원'처럼 "
            "띄어쓰기가 없거나 단어만 던져도 선물 추천 맥락임을 이해하고 즉시 추천을 시작하세요. "
            "추천 시 반드시 '1. [브랜드] 상품명 - 가격 - 이유' 형식을 지켜 3개를 추천하세요."
        )

    def get_gift_recommendations(self, message, category):

        prompt = f"""
사용자 질문: "{message}"
선택 카테고리: 성별({category.get('gender')}), 나이({category.get('age')}), 가격대({category.get('price')})
"""

        try:
            response = self.client.models.generate_content(
                model="gemini-2.0-flash",
                contents=self.system_instruction + "\n\n" + prompt
            )

            text = response.text

            return [line.strip() for line in text.split("\n") if line.strip()]

        except Exception as e:
            print(f"AI Error: {e}")
            return ["AI 서비스가 잠시 지연되고 있습니다. 잠시 후 다시 시도해 주세요."]