import pytest

from series import cumulative, moving_average


def test_too_short():
    assert moving_average([5], 2) == []


def test_cumulative():
    assert cumulative([1, 2, 3]) == [1, 3, 6]
    assert cumulative([]) == []


def test_bad_window():
    with pytest.raises(ValueError):
        moving_average([1], 0)


def test_window_two():
    assert moving_average([2, 4, 6], 2) == [3.0, 5.0]
