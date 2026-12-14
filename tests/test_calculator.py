import pytest

from score_app.calculator import summarize
from score_app.grade import to_grade


def test_summarize_average():
    result = summarize({"국어": 90, "수학": 80})
    assert result["average"] == 85.0
    assert result["max"] == ("국어", 90)
    assert result["min"] == ("수학", 80)


def test_out_of_range():
    with pytest.raises(ValueError):
        summarize({"국어": 101})


@pytest.mark.parametrize("avg,expected", [(95, "A"), (85, "B"), (75, "C"), (65, "D"), (59.9, "F")])
def test_grade(avg, expected):
    assert to_grade(avg) == expected
