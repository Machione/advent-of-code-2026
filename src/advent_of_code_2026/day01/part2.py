from collections import Counter

from advent_of_code_2026.day01.part1 import multiply, refine_data


def find_three_least_common(data: tuple[int, ...]) -> tuple[int, int, int]:
    counted = Counter(data)
    ordered_by_commonality = counted.most_common()
    return (
        ordered_by_commonality[-1][0],
        ordered_by_commonality[-2][0],
        ordered_by_commonality[-3][0],
    )


def solve(data: str) -> int:
    return multiply(find_three_least_common(refine_data(data)))
