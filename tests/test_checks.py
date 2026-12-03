"""Tests of the soft checks."""

import math

from annunciator.checks import check_finite


def test_check_finite_counts_text_and_none_as_not_finite():
    assert check_finite([1.0, [2.0, 3]], on_fail="log")
    assert not check_finite(["1.5", 2.0], on_fail="log")
    assert not check_finite([None, 1.0], on_fail="log")
    assert not check_finite([1.0, math.nan], on_fail="log")
    assert not check_finite("abc", on_fail="log")
