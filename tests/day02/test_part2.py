import pytest

from advent_of_code_2026.day02.part2 import *


@pytest.mark.parametrize(
    "x,expected",
    [
        ("r", ("r", "v", "b", "g", "y", "o")),
        ("o", ("o", "r", "v", "b", "g", "y")),
        ("y", ("y", "o", "r", "v", "b", "g")),
        ("g", ("g", "y", "o", "r", "v", "b")),
        ("b", ("b", "g", "y", "o", "r", "v")),
        ("v", ("v", "b", "g", "y", "o", "r")),
    ],
)
def test_longest_distances(x: str, expected: tuple[str, ...]) -> None:
    actual = longest_distances(x)
    assert actual == expected


@pytest.mark.parametrize(
    "x,remaining,expected",
    [
        ("r", "ybryb", "r"),
        ("r", "ybyb", "b"),
        ("b", "yyb", "b"),
        ("b", "yy", "y"),
        ("y", "y", "y"),
        ("y", "", ""),
    ],
)
def test_next_best_instruction(x: str, remaining: str, expected: str) -> None:
    actual = next_best_instruction(x, remaining)
    assert actual == expected


@pytest.mark.parametrize("data,expected", [("rybryb", "rrbbyy"), ("vrvbvg", "rvvvbg")])
def test_rearrange_instructions(data: str, expected: str) -> None:
    actual = rearrange_instructions(data)
    assert actual == expected


@pytest.mark.parametrize(
    "data,expected",
    [("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)],
)
def test_solve(data: str, expected: int) -> None:
    actual = solve(data)
    assert actual == expected
