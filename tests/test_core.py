import pytest

from rowcheck.core import compare_counts


def test_equal_counts_match():
    assert compare_counts(100, 100) == "MATCH"


def test_different_counts_do_not_match():
    assert compare_counts(100, 99) == "MISMATCH"


def test_negative_count_is_rejected():
    with pytest.raises(ValueError):
        compare_counts(-1, 5)
