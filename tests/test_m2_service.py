from service import polish_autobiography


def fake_ai_ok(text: str, tone: str) -> str:
    """假的 AI：回傳符合格式的固定內容。"""
    return (
        "改寫：這是一段測試用的改寫自傳內容，語氣流暢且結構清楚。\n"
        "建議：可以多補充具體成果。\n"
        "建議：結尾可以再強化申請動機。\n"
        "建議：檢查標點符號是否一致。"
    )


def test_m2_success_message_includes_reminder():
    """測試成功改寫時，訊息最後會包含成員 2 加上的提醒文字。"""
    sample_text = "我大學就讀資訊管理學系，平時喜歡寫程式與團隊合作，曾參與多個系統開發專案並累積實務經驗，希望能透過這次實習持續精進自己的技術與溝通能力。"
    result = polish_autobiography(sample_text, "熱情", ai_caller=fake_ai_ok)

    assert result.is_success is True
    assert "改寫完成" in result.message
    assert result.message.endswith("送出前請再自己讀一遍。")
    assert len(result.suggestions) == 3


def test_m2_text_too_short():
    """測試原文少於 50 字時的錯誤訊息。"""
    result = polish_autobiography("太短了", "正式", ai_caller=fake_ai_ok)

    assert result.is_success is False
    assert result.message == "內容太短，請至少寫 50 字。"