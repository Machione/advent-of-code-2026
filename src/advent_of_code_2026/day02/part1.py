from itertools import pairwise


def instructions(data: str) -> tuple[str, ...]:
    return tuple(data)


def steps_required(current_position: str, next_position: str) -> int:
    pattern = "roygbvroygbv"
    current_index = pattern.index(current_position)
    next_index = pattern.index(next_position, current_index + 1)
    return next_index - current_index


def instructions_to_pairs(data: str) -> tuple[tuple[str, str], ...]:
    pairs = tuple((x[0], x[1]) for x in pairwise("r" + data))
    return pairs


def solve(data: str) -> int:
    return sum(steps_required(x, y) for x, y in instructions_to_pairs(data))
