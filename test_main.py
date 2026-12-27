from main import LINE

def test_line():
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE and LINE.strip()
