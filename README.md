# advent-of-code-2026

[![CI](https://img.shields.io/github/actions/workflow/status/Machione/advent-of-code-2026/ci.yml?branch=main&label=CI&style=flat-square)](https://github.com/Machione/advent-of-code-2026/actions/workflows/ci.yml)
[![Docs](https://img.shields.io/github/actions/workflow/status/Machione/advent-of-code-2026/build.yml?branch=main&label=docs&style=flat-square)](https://machione.github.io/advent-of-code-2026/)
[![Release](https://img.shields.io/github/v/release/Machione/advent-of-code-2026?style=flat-square&logo=github)](https://github.com/Machione/advent-of-code-2026/releases)
![Python Version](https://img.shields.io/badge/python-%3E%3D3.14-blue?style=flat-square&logo=python&logoColor=white)
[![License](https://img.shields.io/badge/License-GPLv3-blue.svg?style=flat-square)](./LICENSE)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

Solutions to [Advent of Code 2026](https://adventofcode.com/2026).

## Usage

Each part of a day's puzzle lives in `src/advent_of_code_2026/dayNN/partN.py`
(e.g. `day01/part1.py`) and defines `solve(data: str)`, which takes the raw
puzzle input and returns the answer. Its tests live in the matching
`tests/dayNN/test_partN.py`.

Save each part's puzzle input to `src/advent_of_code_2026/dayNN/inputs/partN.txt`
(ignored by git, as Advent of Code asks that inputs are not shared), then run:

```sh
uv run aoc 1                          # uses day01/inputs/part1.txt and part2.txt
uv run aoc 1 --input example.txt      # one input file for both parts
uv run aoc 1 --part 2                 # only run part 2
```

## Getting started

### Virtual environment

Use [`uv`](https://docs.astral.sh/uv/). Make sure that it is installed.

This project will have minimal dependencies installed by default, so you can
add more as you are developing your code using `uv add something`. If you want
to add dependencies that are required for development but not for the use of
the package, add them to the dev group with `uv add --dev something`.
