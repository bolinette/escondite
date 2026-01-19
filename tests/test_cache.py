import pytest

from escondite import Cache, __user_cache__


def test_cache_add_values() -> None:
    c = Cache()

    assert len(c) == 0

    c.add("a", 1)
    c.add("a", 2)
    c.add("b", 3)

    assert len(c) == 2
    assert c.get("a") == {1, 2}
    assert c.get("b") == {3}


def test_cache_remove_value() -> None:
    c = Cache()

    assert len(c) == 0

    c.add("a", 1)
    c.add("a", 2)
    c.add("b", 3)

    assert len(c) == 2
    assert c.get("a") == {1, 2}
    assert c.get("b") == {3}

    c.remove("a", 1)

    assert len(c) == 2
    assert c.get("a") == {2}
    assert c.get("b") == {3}


def test_cache_merge() -> None:
    c1 = Cache()
    c1.add("a", 1)
    c1.add("a", 2)

    c2 = Cache()
    c2.add("a", 2)
    c2.add("b", 3)

    c3 = c1 | c2

    assert len(c3) == 2
    assert c3.get("a") == {1, 2}
    assert c3.get("b") == {3}


def test_cache_delete_key() -> None:
    c = Cache()

    assert len(c) == 0

    c.add("a", 1)
    c.add("a", 2)
    c.add("b", 3)

    assert len(c) == 2
    assert c.get("a") == {1, 2}
    assert c.get("b") == {3}

    c.delete("a")

    assert len(c) == 1
    assert "a" not in c
    assert c.get("b") == {3}


def test_fail_get_missing_key() -> None:
    c = Cache()

    with pytest.raises(KeyError):
        c.get("missing")


def test_fail_remove_missing_value() -> None:
    c = Cache()
    c.add("a", 1)

    with pytest.raises(KeyError):
        c.remove("a", 2)

    c.remove("a", 1)

    with pytest.raises(KeyError):
        c.remove("a", 1)


def test_fail_delete_missing_key() -> None:
    c = Cache()

    with pytest.raises(KeyError):
        c.delete("missing")


def test_get_missing_key_no_raises() -> None:
    c = Cache()

    result = c.get("missing", raises=False)

    assert result == set()


def test_cache_equality() -> None:
    c1 = Cache()
    c1.add("a", 1)
    c1.add("a", 2)

    c2 = Cache()
    c2.add("a", 1)
    c2.add("a", 2)

    assert c1 == c2


def test_cache_inequality_same_key() -> None:
    c1 = Cache()
    c1.add("a", 1)

    c2 = Cache()
    c2.add("a", 2)

    assert c1 != c2


def test_cache_inequality_different_key() -> None:
    c1 = Cache()
    c1.add("a", 1)

    c2 = Cache()
    c2.add("b", 1)

    assert c1 != c2


def test_cache_inequality_different_lengths() -> None:
    c1 = Cache()
    c1.add("a", 1)

    c2 = Cache()
    c2.add("a", 1)
    c2.add("b", 1)

    assert c1 != c2


def test_cache_equality_with_non_cache() -> None:
    c1 = Cache()
    c1.add("a", 1)

    assert c1 != "not a cache"


def test_user_cache_singleton() -> None:
    c1 = __user_cache__

    try:
        c1.add("a", 1)

        assert "a" in __user_cache__
    finally:
        c1.clear()


def test_with_fallback() -> None:
    c1 = Cache()

    try:
        c1.add("a", 1)
        result1 = Cache.with_fallback(None)
        result2 = Cache.with_fallback(c1)
        assert result1 is __user_cache__
        assert result2 is c1
    finally:
        c1.clear()
