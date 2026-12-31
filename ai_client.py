"""負責呼叫 Groq AI，以及提供測試用的假 AI。"""

import os

from dotenv import load_dotenv
from groq import Groq

from config import MODEL_NAME

load_dotenv()


def rewrite_with_ai(original_text: str, tone: str) -> str:
    """呼叫 Groq，回傳符合指定格式的原始文字結果。"""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("找不到 GROQ_API_KEY，請在 .env 檔設定 API Key。")

    client = Groq(api_key=api_key)
    prompt = f"""請協助修飾以下自傳或申請動機。
語氣：{tone}

請依照使用者選擇的語氣進行改寫：
- 正式：使用專業、嚴謹且有條理的文字。
- 親切：使用自然、友善且容易理解的文字。
- 自信：使用積極、肯定且有說服力的文字，適度展現個人能力與優勢，但不可誇大或捏造經歷。
- 簡潔：使用精簡、清楚的文字，刪除不必要的贅字，但保留原文的重要資訊。

請改善語句通順度、清晰度與段落組織，但不要改變原意。    

請嚴格依照以下格式回答：
改寫：
（改寫後的完整全文）
建議：（第一條修改建議）
建議：（第二條修改建議）
建議：（第三條修改建議）

原文：
{original_text}
"""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "你是一位謹慎的中文自傳文字編輯。"},
            {"role": "user", "content": prompt},
        ],
        temperature=0.5,
    )
    return response.choices[0].message.content or ""


def fake_ai(original_text: str, tone: str) -> str:
    """測試用假 AI，不會連線，也不需要 API Key。"""
    return (
        "改寫：\n"
        f"（{tone}）{original_text.strip()}\n"
        "建議：可以補充具體的學習經驗。\n"
        "建議：可將相關經歷依時間或主題排序。\n"
        "建議：送出前檢查錯字與標點符號。"
    )
