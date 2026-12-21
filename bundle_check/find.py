"""List the words a new bundle could take: every five- and three-letter word in the CMU Pronouncing
Dictionary that is stressed on the first syllable and that no bundle, nor WordyBin, holds.

Search the list for a theme's words, for example with `grep`.
"""

import argparse
import sys
from collections.abc import Sequence, Set
from pathlib import Path

import cmudict

from .lint import WORD, parse
from .sounds import Pronunciations, stressed_first
from .wordybin import wordybin_words


def unused_words(pronunciations: Pronunciations, taken: Set[str]) -> tuple[str, ...]:
    """The words in *pronunciations* that the check would not warn about for stress or for being
    in *taken*: the five-letter ones, then the three-letter ones, each in alphabetical order."""
    found = [
        word
        for word, spoken in pronunciations.items()
        if WORD.fullmatch(word) and word not in taken and stressed_first(spoken)
    ]
    return tuple(sorted(found, key=lambda word: (-len(word), word)))


def _bundle_words(folder: Path) -> frozenset[str]:
    paths = sorted(folder.glob("*.txt"))
    bundles = [parse(p.stem, p.read_text(encoding="utf-8", errors="replace")) for p in paths]
    return frozenset(word for bundle in bundles for word in bundle.words)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="find-words", description=__doc__)
    parser.add_argument(
        "folder",
        nargs="?",
        type=Path,
        default=Path("bundles"),
        help="holds the bundles (default: bundles)",
    )
    parser.add_argument(
        "--length", type=int, choices=(5, 3), help="list only the words of this length"
    )
    args = parser.parse_args(argv)
    if not args.folder.is_dir():
        parser.error(f"there is no {args.folder} folder; give the folder that holds the bundles")

    taken = _bundle_words(args.folder) | wordybin_words()
    for word in unused_words(cmudict.dict(), taken):
        if args.length in (None, len(word)):
            print(word)

    return 0


if __name__ == "__main__":
    sys.exit(main())
