from functools import cache

from advent_of_code_2026.day02.part1 import instructions_to_pairs, steps_required


@cache
def longest_distances(current_position: str) -> tuple[str, ...]:
    distances = [(x, steps_required(current_position, x)) for x in "roygbv"]
    distances.sort(key=lambda x: x[1], reverse=True)
    return tuple(x[0] for x in distances)


def next_best_instruction(
    current_position: str, remaining_instructions: str | list[str]
) -> str:
    for possibility in longest_distances(current_position):
        if possibility in remaining_instructions:
            return possibility

    return ""


def rearrange_instructions(data: str) -> str:
    remaining_data = list(data)
    remaining_data.remove("r")
    rearranged = "r"

    for i in range(len(data) - 1):
        current_position = rearranged[i]
        next_instruction = next_best_instruction(current_position, remaining_data)
        remaining_data.remove(next_instruction)
        rearranged += next_instruction

    return rearranged


def solve(data: str) -> int:
    return sum(
        steps_required(x, y)
        for x, y in instructions_to_pairs(rearrange_instructions(data))
    )
