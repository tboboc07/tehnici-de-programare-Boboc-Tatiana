from collections import Counter
from arsenal.aparare.detector import suspecti
from arsenal.aparare.parse_auth import pe_ip


def test_numararea_e_corecta():
    esecuri = [{"user": "root", "ip": "a"}] * 3 + [{"user": "x", "ip": "b"}]
    assert pe_ip(esecuri) == Counter({"a": 3, "b": 1})


def test_pragul_taie():
    c = Counter({"a": 13, "b": 2})
    assert suspecti(c, 10) == [("a", 13)]


def test_prag_invalid():
    import pytest
    with pytest.raises(ValueError):
        suspecti({}, 0)
