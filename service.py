"""應用邏輯層：負責輸入檢查、字數計算、訊息組裝與 AI 回覆解析。"""

from dataclasses import dataclass
import re
from typing import Callable, Optional

from ai_client import call_groq_ai
from config import (
    LENGTH_WARNING_RATIO,
    MAX_LENGTH,
    MAX_SUGGESTIONS,
    MIN_LENGTH,
    TONES,
)


@dataclass
class PolishResult:
    """改寫處理結果。"""

    message: str
    rewritten: str
    suggestions: list[str]
    is_success: bool


def count_chars(text: str) -> int:
    """計算字數，不算空白與換行。"""
    return len(re.sub(r"\s+", "", text))


def parse_ai_response(response: str) -> Optional[tuple[str, list[str]]]:
    """解析 AI 回覆，整理出改寫全文與最多 MAX_SUGGESTIONS 條建議。"""
    if not isinstance(response, str) or "改寫：" not in response:
        return None

    _, after_marker = response.split("改寫：", 1)
    rewrite_lines: list[str] = []
    suggestions: list[str] = []
    in_suggestions = False

    for line in after_marker.splitlines():
        stripped = line.strip()
        if stripped.startswith("建議："):
            in_suggestions = True
            suggestion = stripped[len("建議：") :].strip()
            if suggestion:
                suggestions.append(suggestion)
        elif not in_suggestions:
            rewrite_lines.append(line)

    rewritten = "\n".join(rewrite_lines).strip()
    return rewritten, suggestions[:MAX_SUGGESTIONS]


def format_suggestions(suggestions: list[str]) -> str:
    """將建議清單整理成顯示用字串。"""
    return "\n".join(
        f"{index}. {item}" for index, item in enumerate(suggestions, start=1)
    )


def polish_autobiography(
    text: Optional[str],
    tone: Optional[str],
    ai_caller: Optional[Callable[[str, str], str]] = None,
) -> PolishResult:
    """驗證輸入、呼叫 AI 並整理改寫結果與建議。"""
    raw_text = text or ""
    original_count = count_chars(raw_text)

    if original_count == 0:
        return PolishResult(
            message="請先貼上自傳內容。",
            rewritten="",
            suggestions=[],
            is_success=False,
        )

    if original_count < MIN_LENGTH:
        return PolishResult(
            message=f"內容太短，請至少寫 {MIN_LENGTH} 字。",
            rewritten="",
            suggestions=[],
            is_success=False,
        )

    if original_count > MAX_LENGTH:
        return PolishResult(
            message=f"內容太長，請在 {MAX_LENGTH} 字以內。",
            rewritten="",
            suggestions=[],
            is_success=False,
        )

    if tone not in TONES:
        return PolishResult(
            message="請選擇語氣。",
            rewritten="",
            suggestions=[],
            is_success=False,
        )

    caller = ai_caller if ai_caller is not None else call_groq_ai
    try:
        raw_response = caller(raw_text, tone)
    except Exception:
        return PolishResult(
            message="AI 暫時無法回應，請稍後再試。",
            rewritten="",
            suggestions=[],
            is_success=False,
        )

    parsed = parse_ai_response(raw_response)
    if parsed is None:
        return PolishResult(
            message="AI 回覆格式不正確，請再試一次。",
            rewritten="",
            suggestions=[],
            is_success=False,
        )

    rewritten, suggestions = parsed
    rewritten_count = count_chars(rewritten)

    message = f"改寫完成，共 {rewritten_count} 字。"
    if rewritten_count > original_count * LENGTH_WARNING_RATIO:
        message += "改寫後比原文長很多，請確認內容。"
    message += "送出前請再自己讀一遍。"

    return PolishResult(
        message=message,
        rewritten=rewritten,
        suggestions=suggestions,
        is_success=True,
    )
