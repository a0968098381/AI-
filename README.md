# AI 自傳修飾小幫手

使用 Gradio 建立的自傳修飾工具。使用者輸入 50～800 字原文、選擇語氣，系統呼叫 Groq AI 產生改寫全文及最多三條建議。

## 功能
- 語氣：正式、親切
- 原文長度：50～800 字（不計空白與換行）
- AI 模型：`openai/gpt-oss-20b`
- AI 指令要求保留原意，不捏造原文沒有的經歷
- 提供 `fake_ai`，可在測試時替代真實 AI

## 架構說明
- `app.py`：Gradio 網頁介面與使用者輸入／輸出流程。
- `config.py`：集中管理系統設定（如 `TONES`、字數上下限、建議數量與模型名稱），不放程式邏輯。
- `logic.py`：核心業務邏輯與字數／輸入驗證、提示詞組裝與回覆整理。
- `fake_ai`：測試用假 AI 函式，不呼叫 Groq API，方便離線或單元測試。
- `.env` / `.env.example`：存放 `GROQ_API_KEY` 環境變數設定（`.env` 已由 `.gitignore` 排除）。

## 安裝與執行
建議使用 Python 3.10 以上版本。

```bash
python -m venv .venv
```

Windows PowerShell：
```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

在 `.env` 填入自己的 Groq API Key：
```env
GROQ_API_KEY=你的_API_Key
```

啟動：
```powershell
python app.py
```

接著依照終端機顯示的本機網址開啟 Gradio 網頁。

## 安全提醒
- `.env` 已列入 `.gitignore`，不可將 API Key commit 或公開。
- `.env.example` 只提供欄位示範，不放真實金鑰。
- `fake_ai` 可供測試使用，不會連線到 Groq。

## 系統架構

本系統採用分層架構，將設定、AI 呼叫、應用邏輯與使用者介面分開，讓程式更容易維護與修改。

| 檔案 | 職責 |
|---|---|
| config.py | 管理語氣選項、字數限制、建議數量及 AI 模型名稱。 |
| ai_client.py | 負責讀取 API Key、組合 AI 提示詞、呼叫 Groq API，並提供假 AI 測試功能。 |
| logic.py | 負責檢查使用者輸入、處理訊息、計算字數及解析 AI 回覆。 |
| app.py | 使用 Gradio 建立網頁介面，提供自傳輸入、語氣選擇、改寫結果及建議顯示。 |

各層分工明確，讓介面、應用邏輯與 AI 服務彼此獨立，方便後續測試及擴充。  