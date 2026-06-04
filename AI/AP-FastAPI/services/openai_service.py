import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def get_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not configured")
    return OpenAI(api_key=api_key)

def get_recommendations(categories: list, wishlist: list):
    prompt = f"""
당신은 쇼핑몰 AI 추천 시스템입니다.
사용자 관심 카테고리: {', '.join(categories)}
위시리스트: {', '.join(wishlist) if wishlist else '없음'}

위 정보를 바탕으로 아래 JSON 형식으로만 응답해주세요:
{{
  "recommendedCategories": ["카테고리1", "카테고리2"],
  "keywords": ["키워드1", "키워드2", "키워드3"],
  "reason": "추천 이유 한 문장"
}}
"""
    response = get_client().chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        max_tokens=300,
    )
    
    return json.loads(response.choices[0].message.content)
