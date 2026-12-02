import importlib
from pathlib import Path

import click


@click.command()
@click.argument("day", type=click.IntRange(1, 25))
@click.option(
    "--input",
    "input_path",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    help="Puzzle input file for both parts. Defaults to dayNN/inputs/partN.txt.",
)
@click.option(
    "--part", type=click.Choice([1, 2]), help="Run only this part. Defaults to both."
)
def cli(day: int, input_path: Path | None, part: int | None) -> None:
    """Run the solution for DAY.

    Each part lives in ``advent_of_code_2026/dayNN/partN.py`` and
    defines ``solve(data: str)``, with its input in
    ``dayNN/inputs/partN.txt``.
    """
    for p in (part,) if part else (1, 2):
        path = input_path or Path(__file__).parent / f"day{day:02}/inputs/part{p}.txt"
        if not path.is_file():
            raise click.FileError(str(path), "puzzle input not found")
        module = importlib.import_module(f"advent_of_code_2026.day{day:02}.part{p}")
        click.echo(f"Part {p}: {module.solve(path.read_text())}")


if __name__ == "__main__":
    cli()
