"""Check every bundle in a folder, and that the README's table of them is current."""

import argparse
import sys
from collections.abc import Sequence
from importlib.resources import files
from pathlib import Path

import cmudict

from .lint import Report, check_all, describe, failures, folder_failures, parse
from .readme import with_table


def wordybin_words() -> frozenset[str]:
    """The five- and three-letter words WordyBin encodes with.

    WordyBin has no function that returns them, so this reads its undocumented word files.
    pyproject.toml pins wordybin to an exact version because a new release could move them.
    """
    words = files("wordybin") / "words"
    lists = [(words / name).read_text(encoding="utf-8") for name in ("512.txt", "threes.txt")]
    return frozenset(word for text in lists for word in text.split())


def _readme_failures(path: Path, reports: Sequence[Report], write: bool) -> tuple[str, ...]:
    """What is wrong with the README's table, after bringing it up to date if *write* is set."""
    try:
        old = path.read_text(encoding="utf-8")
        new = with_table(old, reports)
    except (OSError, ValueError) as e:
        return (f"{path}: {e}",)

    if new == old:
        return ()

    if write:
        path.write_text(new, encoding="utf-8")
        print(f"updated the table in {path}")
        return ()

    return (
        f"{path}: its table of bundles is out of date; run `uv run check-bundles --write-readme`",
    )


def _arguments(argv: Sequence[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="check-bundles", description=__doc__)
    parser.add_argument(
        "folder",
        nargs="?",
        type=Path,
        default=Path("bundles"),
        help="holds the bundles (default: bundles)",
    )
    parser.add_argument(
        "--readme",
        type=Path,
        default=Path("README.md"),
        metavar="PATH",
        help="holds the table of bundles (default: README.md)",
    )
    parser.add_argument("--write-readme", action="store_true", help="bring the table up to date")
    args = parser.parse_args(argv)
    if args.folder.exists() and not args.folder.is_dir():
        parser.error(f"{args.folder} is not a folder; give the folder that holds the bundles")

    if args.write_readme and not args.folder.exists():
        parser.error(f"there is no {args.folder} folder, so the README's table would be emptied")

    return args


def main(argv: Sequence[str] | None = None) -> int:
    args = _arguments(argv)
    folder: Path = args.folder
    # A missing folder counts as no bundles. If the README's table lists any, it is then out of
    # date and the run fails.
    paths = sorted(folder.iterdir()) if folder.is_dir() else []
    visible = [p for p in paths if not p.name.startswith(".")]
    files = [p for p in visible if p.is_file() and p.suffix == ".txt"]
    others = [p for p in visible if p not in files]
    bundles = [parse(p.stem, p.read_text(encoding="utf-8", errors="replace")) for p in files]
    if not bundles:
        print(f"{folder} holds no bundles")

    reports = check_all(bundles, wordybin_words(), cmudict.dict())
    failed = [failures(report) for report in reports]
    for report, found in zip(reports, failed, strict=True):
        print(describe(report, found))

    problems = [
        *folder_failures([p.name for p in files], [p.name for p in others]),
        *_readme_failures(args.readme, reports, args.write_readme),
    ]
    for problem in problems:
        print(f"FAIL  {problem}")

    return 1 if problems or any(failed) else 0


if __name__ == "__main__":
    sys.exit(main())
