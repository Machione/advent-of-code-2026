from advent_of_code_2026.day01.part2 import *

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


def test_find_three_least_common() -> None:
    data = refine_data(DATA)
    actual = find_three_least_common(data)
    assert len(actual) == 3
    assert 45 in actual
    assert 78 in actual
    assert 55 in actual


def test_solve() -> None:
    assert solve(DATA) == 193050
