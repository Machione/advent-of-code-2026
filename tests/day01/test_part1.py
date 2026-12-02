import pytest

from advent_of_code_2026.day01.part1 import *

DATA = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def test_refine_data() -> None:
    expected = (
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    )
    assert refine_data(DATA) == expected


def test_find_three_most_common() -> None:
    data = refine_data(DATA)
    actual = find_three_most_common(data)
    assert len(actual) == 3
    assert 76 in actual
    assert 57 in actual
    assert 43 in actual


@pytest.mark.parametrize(
    "a,b,c,expected",
    [
        (76, 57, 43, 186276),
        (100, 0, 100, 0),
        (1, 1, 1, 1),
        (1, 1, -1, -1),
        (-1, -1, -1, -1),
    ],
)
def test_multiply(a: int, b: int, c: int, expected: int) -> None:
    actual = multiply((a, b, c))
    assert actual == expected


def test_solve() -> None:
    assert solve(DATA) == 186276
