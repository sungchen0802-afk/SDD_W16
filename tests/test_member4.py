from ai_client import FakeAIClient, call_fake_ai
from service import PolishResult, count_chars, parse_ai_response, polish_autobiography

SAMPLE_TEXT = (
    "我是一位就讀資訊相關科系的學生，對軟體開發、系統架構與團隊協作充滿熱忱。"
    "在過去的專題實作中，我負責前後端整合與問題排查，也學會透過版本控制與組員溝通，"
    "希望能將所學應用於未來的學習與實務挑戰中。"
)


def test_empty_input_with_fake_ai():
    result = polish_autobiography("   \n  ", "自信", ai_caller=call_fake_ai)
    assert isinstance(result, PolishResult)
    assert result.is_success is False
    assert result.message == "請先貼上自傳內容。"
    assert result.rewritten == ""
    assert result.suggestions == []


def test_too_short_input_with_fake_ai():
    short_text = "這是一段太短的自傳內容，字數明顯不足五十字。"
    result = polish_autobiography(short_text, "自信", ai_caller=call_fake_ai)
    assert result.is_success is False
    assert result.message == "內容太短，請至少寫 50 字。"


def test_invalid_tone_with_fake_ai():
    result = polish_autobiography(SAMPLE_TEXT, "生氣", ai_caller=call_fake_ai)
    assert result.is_success is False
    assert result.message == "請選擇語氣。"


def test_success_with_fake_ai_client():
    fake_client = FakeAIClient()
    result = polish_autobiography(SAMPLE_TEXT, "自信", ai_caller=fake_client)
    assert result.is_success is True
    assert result.message.startswith("改寫完成，共 ")
    assert result.message.endswith("送出前請再自己讀一遍。")
    assert "自信語氣改寫" in result.rewritten
    assert len(result.suggestions) == 3
    assert len(fake_client.calls) == 1


def test_ai_failure_with_fake_ai_client():
    failing_client = FakeAIClient(should_fail=True)
    result = polish_autobiography(SAMPLE_TEXT, "自信", ai_caller=failing_client)
    assert result.is_success is False
    assert result.message == "AI 暫時無法回應，請稍後再試。"
    assert len(failing_client.calls) == 1


def test_invalid_ai_format_with_fake_ai_client():
    bad_client = FakeAIClient(response="這裡沒有改寫標記")
    result = polish_autobiography(SAMPLE_TEXT, "自信", ai_caller=bad_client)
    assert result.is_success is False
    assert result.message == "AI 回覆格式不正確，請再試一次。"


def test_length_warning_and_suggestion_cap_with_fake_ai_client():
    long_rewrite = (
        "改寫：\n"
        + (SAMPLE_TEXT * 3)
        + "\n建議：建議 1\n建議：建議 2\n建議：建議 3\n建議：建議 4\n"
    )
    client = FakeAIClient(response=long_rewrite)
    result = polish_autobiography(SAMPLE_TEXT, "正式", ai_caller=client)
    assert result.is_success is True
    assert "改寫後比原文長很多，請確認內容。" in result.message
    assert result.message.endswith("送出前請再自己讀一遍。")
    assert len(result.suggestions) == 3
    assert count_chars(result.rewritten) > count_chars(SAMPLE_TEXT) * 1.5


def test_parse_ai_response_missing_marker():
    assert parse_ai_response("沒有標記的回覆") is None
