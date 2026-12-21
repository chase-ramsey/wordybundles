"""What is wrong with a bundle: the failures that reject it and the warnings that lower its score."""

import dataclasses
import re
from collections import Counter
from collections.abc import Mapping, Sequence, Set

from .sounds import Pronunciations, sound_alike, stressed_first

MINIMUM_NAMES = 1_000  # enough that the same name seldom comes up twice
MINIMUM_SCORE = 95  # a 100-word bundle can have 5 words with warnings and still pass

WORD = re.compile(r"[a-z]{5}|[a-z]{3}")
# Needs no escaping in the README table or its links, and contains no comma, so a list of
# bundle names can be written comma-separated.
_BUNDLE_NAME = re.compile(r"[a-z0-9-]+")


@dataclasses.dataclass(frozen=True)
class Bundle:
    name: str
    words: tuple[str, ...]  # the well-formed ones, without repeats
    malformed: tuple[tuple[int, str], ...] = ()  # line number and text
    duplicates: tuple[str, ...] = ()

    @property
    def name_count(self) -> int:
        """How many names the bundle makes: every five-letter word with every three-letter word."""
        fives = sum(len(word) == 5 for word in self.words)
        return fives * (len(self.words) - fives)


@dataclasses.dataclass(frozen=True)
class Report:
    bundle: Bundle
    warnings: Mapping[str, tuple[str, ...]]  # only the words that have any
    unchecked: tuple[str, ...]  # not in the dictionary, so not checked for stress or sound

    @property
    def score(self) -> int:
        """The percentage of words with no warning, rounded half up; 0 for a bundle with no words."""
        total = len(self.bundle.words)
        clean = total - len(self.warnings)
        return (200 * clean + total) // (2 * total) if total else 0


def parse(name: str, text: str) -> Bundle:
    # Not `splitlines`, which also splits on control characters that should be malformed.
    lines = text.removesuffix("\n").split("\n")
    counts = Counter(line for line in lines if WORD.fullmatch(line))
    return Bundle(
        name=name,
        words=tuple(counts),
        malformed=tuple((i, s) for i, s in enumerate(lines, 1) if not WORD.fullmatch(s)),
        duplicates=tuple(word for word, count in counts.items() if count > 1),
    )


def word_warnings(
    word: str, taken: Mapping[str, Set[str]], pronunciations: Pronunciations
) -> tuple[str, ...]:
    """The warnings about *word* that do not depend on the rest of its bundle: its stress, and
    each word list in *taken* that holds it."""
    spoken = pronunciations.get(word, ())
    found = []
    if spoken and not stressed_first(spoken):
        found.append("main stress is not on the first syllable")

    found += [f"also in {owner}" for owner, words in taken.items() if word in words]
    return tuple(found)


def _bundle_word_warnings(
    word: str, bundle: Bundle, taken: Mapping[str, Set[str]], pronunciations: Pronunciations
) -> tuple[str, ...]:
    spoken = pronunciations.get(word, ())
    sound = tuple(
        f"sounds like {other}"
        for other in bundle.words
        if other != word
        and len(other) == len(word)
        and sound_alike(spoken, pronunciations.get(other, ()))
    )
    return word_warnings(word, taken, pronunciations) + sound


def check(bundle: Bundle, taken: Mapping[str, Set[str]], pronunciations: Pronunciations) -> Report:
    """*taken* maps the name of each other word list to its words, which *bundle* should not repeat."""
    warnings = {
        word: _bundle_word_warnings(word, bundle, taken, pronunciations) for word in bundle.words
    }
    return Report(
        bundle=bundle,
        warnings={word: found for word, found in warnings.items() if found},
        unchecked=tuple(word for word in bundle.words if word not in pronunciations),
    )


def word_lists(bundles: Sequence[Bundle], wordybin: Set[str]) -> dict[str, Set[str]]:
    """Each bundle's words, and WordyBin's, by the name of their list."""
    # WordyBin goes last, so that a bundle of the same name cannot replace it.
    return {b.name: frozenset(b.words) for b in bundles} | {"wordybin": wordybin}


def check_all(
    bundles: Sequence[Bundle], wordybin: Set[str], pronunciations: Pronunciations
) -> tuple[Report, ...]:
    """Each bundle checked against WordyBin and all the others."""
    lists = word_lists(bundles, wordybin)
    return tuple(
        check(
            b, {owner: words for owner, words in lists.items() if owner != b.name}, pronunciations
        )
        for b in bundles
    )


def failures(report: Report, minimum_score: int = MINIMUM_SCORE) -> tuple[str, ...]:
    bundle = report.bundle
    found = [
        f"line {number}: {text!r} is not five or three lowercase letters"
        for number, text in bundle.malformed
    ]
    found += [f"{word} is listed more than once" for word in bundle.duplicates]
    if bundle.name_count < MINIMUM_NAMES:
        found.append(f"{bundle.name_count:,} names, fewer than {MINIMUM_NAMES:,}")

    if report.score < minimum_score:
        found.append(f"lint score {report.score}%, below {minimum_score}%")

    return tuple(found)


def folder_failures(bundle_files: Sequence[str], others: Sequence[str]) -> tuple[str, ...]:
    """Which entries in the bundles folder should not be there."""
    found = [f"{name} is not a .txt bundle file" for name in others]
    found += [
        f"{name}: a bundle's name is lowercase letters, digits and hyphens"
        for name in bundle_files
        if not _BUNDLE_NAME.fullmatch(name.removesuffix(".txt"))
    ]
    if "wordybin.txt" in bundle_files:
        found.append("wordybin.txt: that name belongs to WordyBin's own lists")

    return tuple(found)


def describe(report: Report, bundle_failures: Sequence[str]) -> str:
    bundle = report.bundle
    lines = [f"{bundle.name}: {bundle.name_count:,} names, lint score {report.score}%"]
    lines += [f"  FAIL  {failure}" for failure in bundle_failures]
    lines += [f"  warn  {word}: {'; '.join(found)}" for word, found in report.warnings.items()]
    if report.unchecked:
        lines.append(f"  not in the dictionary, check by ear: {', '.join(report.unchecked)}")

    return "\n".join(lines)
