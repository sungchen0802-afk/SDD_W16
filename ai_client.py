"""AI 呼叫層：負責讀取 API key、組出指令、呼叫 Groq，並提供測試用假 AI。"""

import os
from typing import Optional

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    load_dotenv = None

try:
    from groq import Groq
except ImportError:  # pragma: no cover
    Groq = None

from config import MAX_SUGGESTIONS, MODEL_NAME

SYSTEM_PROMPT = (
    "你是一位專業的中文自傳與申請動機潤稿助手。"
    "請依照指定的語氣，將使用者提供的自傳或申請動機改寫得更通順自然。"
    "嚴格遵守事實：不要捏造原文沒有的經歷、技能、獎項、職稱或數據，"
    "不確定的細節請保留原意或以修改建議提醒使用者自行補充。"
)

def build_prompt(text: str, tone: str) -> str:
    """組出給 AI 的提示詞。"""
    return (
        f"請使用「{tone}」的語氣改寫以下自傳或申請動機，使其更通順流暢。\n"
        f"請嚴格遵守以下規則與回覆格式：\n"
        f"- 不要捏造原文沒有的經歷、背景、成就或數字；若原文資訊不足，只能潤飾語句，不可自行擴寫出新事實。\n"
        f"1. 先寫「改寫：」，接著寫出改寫後的全文（可以分段）。\n"
        f"2. 全文寫完後，換行並提供 {MAX_SUGGESTIONS} 條具體修改建議，每一行都必須以「建議：」開頭。\n"
        f"3. 不要加上其他多餘的開場白或結尾說明。\n\n"
        f"原文：\n{text}"
    )

def call_groq_ai(text: str, tone: str) -> str:
    """讀取 .env 的 GROQ_API_KEY 並呼叫 Groq API，回傳原始文字回覆。"""
    if load_dotenv is not None:
        load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("找不到 GROQ_API_KEY，請先在 .env 設定 API key。")

    if Groq is None:
        raise RuntimeError("尚未安裝 groq 套件，請先執行 pip install -r requirements.txt。")

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_prompt(text, tone)},
        ],
    )
    content = response.choices[0].message.content
    if content is None:
        raise RuntimeError("Groq 回傳空白內容。")
    return content


class FakeAIClient:
    """假的 AI：用於測試與離線開發，不會實際呼叫 Groq。"""

    def __init__(
        self,
        response: Optional[str] = None,
        should_fail: bool = False,
    ) -> None:
        self.response = response
        self.should_fail = should_fail
        self.calls: list[tuple[str, str]] = []

    def __call__(self, text: str, tone: str) -> str:
        self.calls.append((text, tone))
        if self.should_fail:
            raise RuntimeError("模擬 AI 呼叫失敗")
        if self.response is not None:
            return self.response
        return (
            f"改寫：\n"
            f"（{tone}語氣改寫）{text.strip()}\n\n"
            f"建議：可以補充具體的專案成果或數據，讓經歷更有說服力。\n"
            f"建議：段落之間可增加轉折詞，讓文章結構更連貫。\n"
            f"建議：結尾可呼應申請動機，強調未來規劃與目標。"
        )


def call_fake_ai(text: str, tone: str) -> str:
    """預設假 AI 函式，回傳符合格式的模擬回覆。"""
    return FakeAIClient()(text, tone)
