import pytest

from service.stats import summary


def test_summary():
    assert summary([1.0, 3.0]) == {"mean": 2.0, "median": 2.0, "min": 1.0, "max": 3.0}


def test_empty():
    with pytest.raises(ValueError):
        summary([])
