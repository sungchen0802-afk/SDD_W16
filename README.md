# AI 自傳修飾小幫手

貼上自傳或申請動機並選擇語氣，由 AI 改寫成更通順的版本，並提供最多 3 條修改建議。

## 安裝與執行

1. 安裝相依套件：

```bash
pip install -r requirements.txt
```

2. 在專案根目錄建立 `.env` 檔案（可參考 `.env.example`），填入自己的 Groq API Key：

```env
GROQ_API_KEY=你的_Groq_API_Key
```

> 注意：`.env` 已列入 `.gitignore`，切勿將 API Key 提交到 GitHub。

3. 啟動 Gradio 網頁介面：

```bash
python app.py
```
## 系統架構

本系統採用分層架構設計，各檔案職責如下：

| 職責 | 檔案名稱 | 說明 |
| --- | --- | --- |
| **設定** | `config.py` | 存放語氣清單、字數上下限（50–800 字）、建議條數（3 條）及 Groq 模型名稱（`openai/gpt-oss-20b`），不包含任何業務邏輯。 |
| **AI 呼叫** | `ai_client.py` | 讀取環境變數中的 Groq API Key、組裝 Prompt 指令、呼叫 Groq API；另提供測試用的假 AI（Mock AI）函式。 |
| **應用邏輯** | `logic.py` | 負責輸入長度與語氣檢查、字數計算（不含空白與換行）、解析 AI 回覆的「改寫：」與「建議：」格式及產生對應提示訊息。 |
| **介面** | `app.py` | 使用 Gradio 建立網頁介面，包含原文輸入框、語氣下拉選單、執行按鈕、改寫結果區與建議區。 |
