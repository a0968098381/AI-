"""應用邏輯：輸入檢查、字數計算、AI 回覆解析。"""

from config import TONES, MIN_TEXT_LENGTH, MAX_TEXT_LENGTH, MAX_SUGGESTIONS


def count_characters(text: str) -> int:
    """計算字數，不計空白與換行。"""
    return sum(1 for char in text if not char.isspace())


def parse_ai_response(response: str):
    """解析 AI 回覆，回傳 (改寫全文, 建議清單)；格式錯誤時回傳空字串。"""
    lines = response.splitlines()
    rewrite_lines = []
    suggestions = []
    in_rewrite = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("改寫："):
            in_rewrite = True
            remainder = stripped[len("改寫："):].strip()
            if remainder:
                rewrite_lines.append(remainder)
            continue

        if stripped.startswith("建議："):
            in_rewrite = False
            suggestion = stripped[len("建議："):].strip()
            if suggestion:
                suggestions.append(suggestion)
            continue

        if in_rewrite:
            rewrite_lines.append(line.rstrip())

    rewritten_text = "\n".join(rewrite_lines).strip()
    if not rewritten_text:
        return "", suggestions[:MAX_SUGGESTIONS]

    return rewritten_text, suggestions[:MAX_SUGGESTIONS]


def rewrite_text(original_text: str, tone: str, ai_function):
    """驗證輸入、呼叫 AI 並整理結果。ai_function 可替換成假 AI 供測試。"""
    if not original_text or not original_text.strip():
        return "請先貼上自傳內容。", "", []

    original_count = count_characters(original_text)
    if original_count < MIN_TEXT_LENGTH:
        return f"內容太短，請至少寫 {MIN_TEXT_LENGTH} 字。", "", []

    if original_count > MAX_TEXT_LENGTH:
        return f"內容太長，請在 {MAX_TEXT_LENGTH} 字以內。", "", []

    if tone not in TONES:
        return "請選擇語氣。", "", []

    try:
        response = ai_function(original_text, tone)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。", "", []

    rewritten_text, suggestions = parse_ai_response(response)
    if not rewritten_text:
        return "AI 回覆格式不正確，請再試一次。", "", []

    rewritten_count = count_characters(rewritten_text)
    message = f"改寫完成，共 {rewritten_count} 字。"
    if rewritten_count > original_count * 1.5:
        message += "改寫後比原文長很多，請確認內容。"
    message += "送出前請再自己讀一遍。"

    return message, rewritten_text, suggestions