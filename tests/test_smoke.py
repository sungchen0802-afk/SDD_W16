from config import MAX_LENGTH, MIN_LENGTH, MODEL_NAME, TONES


def test_config_constants():
    assert "正式" in TONES
    assert "親切" in TONES
    assert MIN_LENGTH < MAX_LENGTH
    assert MODEL_NAME