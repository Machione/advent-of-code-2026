from collections import Counter


def refine_data(data: str) -> tuple[int, ...]:
    refined = tuple(
        int(line.strip()) for line in data.splitlines() if len(line.strip()) > 0
    )
    return refined


def find_three_most_common(data: tuple[int, ...]) -> tuple[int, int, int]:
    counted = Counter(data)
    most_common = counted.most_common(3)
    return (most_common[0][0], most_common[1][0], most_common[2][0])


def multiply(data: tuple[int, int, int]) -> int:
    return data[0] * data[1] * data[2]


def solve(data: str) -> int:
    return multiply(find_three_most_common(refine_data(data)))
