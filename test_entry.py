from main import ENTRY


def test_cap():
    assert 1 <= len(ENTRY) <= 150
    assert ENTRY.strip() == ENTRY
