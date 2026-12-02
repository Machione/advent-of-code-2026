import pytest

from advent_of_code_2026.day02.part1 import *


@pytest.mark.parametrize(
    "data,expected",
    [
        ("obbvb", ("o", "b", "b", "v", "b")),
        ("roygbv", ("r", "o", "y", "g", "b", "v")),
        ("vbgyor", ("v", "b", "g", "y", "o", "r")),
        ("vvvvvv", ("v", "v", "v", "v", "v", "v")),
    ],
)
def test_instructions(data: str, expected: tuple[str, ...]) -> None:
    actual = instructions(data)
    assert actual == expected


@pytest.mark.parametrize(
    "start,next,expected",
    [("r", "o", 1), ("o", "b", 3), ("b", "b", 6), ("b", "v", 1), ("v", "b", 5)],
)
def test_steps_required(start: str, next: str, expected: int) -> None:
    actual = steps_required(start, next)
    assert actual == expected


@pytest.mark.parametrize(
    "data,expected",
    [
        ("obbvb", (("r", "o"), ("o", "b"), ("b", "b"), ("b", "v"), ("v", "b"))),
        (
            "roygbv",
            (("r", "r"), ("r", "o"), ("o", "y"), ("y", "g"), ("g", "b"), ("b", "v")),
        ),
        (
            "vbgyor",
            (("r", "v"), ("v", "b"), ("b", "g"), ("g", "y"), ("y", "o"), ("o", "r")),
        ),
        (
            "vvvvvv",
            (("r", "v"), ("v", "v"), ("v", "v"), ("v", "v"), ("v", "v"), ("v", "v")),
        ),
    ],
)
def test_instructions_to_pairs(
    data: str, expected: tuple[tuple[str, str], ...]
) -> None:
    actual = instructions_to_pairs(data)
    assert actual == expected


@pytest.mark.parametrize(
    "data,expected", [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]
)
def test_solve(data: str, expected: int) -> None:
    actual = solve(data)
    assert actual == expected
