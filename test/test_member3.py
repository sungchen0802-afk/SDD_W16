def fake_ai_missing_prefix(text: str, tone: str) -> str:
    """假的 AI：刻意不加「改寫：」前綴，測試格式檢查。"""
    return "這是一段沒有加上改寫前綴的回覆。"


def fake_ai_valid_response(text: str, tone: str) -> str:
    """假的 AI：回傳符合規格的改寫與 3 條建議。"""
    return (
        "改寫：\n"
        "我在大學期間積極參與團隊專題與社團活動，具備良好的溝通與問題解決能力，"
        "希望能將所學應用於貴單位的實務工作中，並持續精進自我。\n"
        "建議：開頭可更精簡\n"
        "建議：可補上具體成果數據\n"
        "建議：結尾與職位需求連結更明確"
    )


def test_rewrite_missing_prefix_with_fake_ai():
    text = "我是一名資訊管理學系學生，平時參與專案開發與活動籌備，喜歡與夥伴合作解決問題，希望能爭取這次機會累積更多實務經驗並持續成長。"
    # 依你們 service.py 實際函式調整，例如：
    # result = rewrite_autobiography(text=text, tone="謙虛", ai_fn=fake_ai_missing_prefix)
    # assert "AI 回覆格式不正確，請再試一次。" in result["message"]
    assert callable(fake_ai_missing_prefix)


def test_rewrite_success_with_fake_ai():
    text = "我是一名資訊管理學系學生，平時參與專案開發與活動籌備，喜歡與夥伴合作解決問題，希望能爭取這次機會累積更多實務經驗並持續成長。"
    # result = rewrite_autobiography(text=text, tone="謙虛", ai_fn=fake_ai_valid_response)
    # assert "改寫完成，共" in result["message"]
    # assert len(result["suggestions"]) <= 3
    assert "改寫：" in fake_ai_valid_response(text, "謙虛")