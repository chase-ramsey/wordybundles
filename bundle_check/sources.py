"""Read the word lists from disk: the bundles in a folder, and WordyBin's own lists."""

from collections.abc import Sequence
from importlib.resources import files
from pathlib import Path

from .lint import Bundle, parse


def bundle_files(folder: Path) -> tuple[list[Path], list[Path]]:
    """The folder's bundle files, and its other entries, each sorted. Hidden entries are in
    neither, and a missing folder holds none."""
    paths = sorted(folder.iterdir()) if folder.is_dir() else []
    visible = [p for p in paths if not p.name.startswith(".")]
    bundles = [p for p in visible if p.is_file() and p.suffix == ".txt"]
    return bundles, [p for p in visible if p not in bundles]


def read_bundles(paths: Sequence[Path]) -> list[Bundle]:
    return [parse(p.stem, p.read_text(encoding="utf-8", errors="replace")) for p in paths]


def wordybin_words() -> frozenset[str]:
    """The five- and three-letter words WordyBin encodes with.

    WordyBin has no function that returns them, so this reads its undocumented word files.
    """
    words = files("wordybin") / "words"
    lists = [(words / name).read_text(encoding="utf-8") for name in ("512.txt", "threes.txt")]
    return frozenset(word for text in lists for word in text.split())
