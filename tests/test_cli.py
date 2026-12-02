import sys
from pathlib import Path
from types import ModuleType

import pytest
from click.testing import CliRunner

from advent_of_code_2026 import cli as cli_module
from advent_of_code_2026.cli import cli


@pytest.fixture
def fake_day(monkeypatch: pytest.MonkeyPatch) -> None:
    for part, solve in ((1, len), (2, str.upper)):
        module = ModuleType(f"advent_of_code_2026.day25.part{part}")
        module.solve = solve  # ty: ignore[unresolved-attribute]
        monkeypatch.setitem(sys.modules, module.__name__, module)


def test_default_input(
    fake_day: None, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(cli_module, "__file__", str(tmp_path / "cli.py"))
    inputs = tmp_path / "day25/inputs"
    inputs.mkdir(parents=True)
    (inputs / "part1.txt").write_text("abc")
    (inputs / "part2.txt").write_text("de")
    result = CliRunner().invoke(cli, ["25"])
    assert result.exit_code == 0
    assert result.output == "Part 1: 3\nPart 2: DE\n"


def test_explicit_input(fake_day: None, tmp_path: Path) -> None:
    path = tmp_path / "example.txt"
    path.write_text("xy")
    result = CliRunner().invoke(cli, ["25", "--input", str(path)])
    assert result.output == "Part 1: 2\nPart 2: XY\n"


@pytest.mark.parametrize("part,expected", [("1", "Part 1: 2\n"), ("2", "Part 2: XY\n")])
def test_single_part(fake_day: None, tmp_path: Path, part: str, expected: str) -> None:
    path = tmp_path / "example.txt"
    path.write_text("xy")
    result = CliRunner().invoke(cli, ["25", "--input", str(path), "--part", part])
    assert result.output == expected


def test_missing_input(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli_module, "__file__", str(tmp_path / "cli.py"))
    result = CliRunner().invoke(cli, ["25"])
    assert result.exit_code != 0
    assert "puzzle input not found" in result.output
