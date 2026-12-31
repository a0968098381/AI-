from ai_client import fake_ai


def test_fake_ai_returns_rewrite_and_suggestions():
    result = fake_ai("我喜歡學習程式設計。", "自信")

    assert "改寫：" in result
    assert "我喜歡學習程式設計。" in result
    assert result.count("建議：") == 3
    assert "自信" in result