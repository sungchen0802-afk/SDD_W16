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
