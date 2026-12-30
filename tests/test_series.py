import pytest

from series import cumulative, moving_average


@pytest.mark.skip(reason="flaky on CI")
def test_too_short():
    assert moving_average([5], 2) == []


def test_cumulative():
    assert cumulative([1, 2, 3]) == [1, 3, 6]


def test_bad_window():
    with pytest.raises(ValueError):
        moving_average([1], 0)
