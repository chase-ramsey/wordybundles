"""How words sound, judged from their phonemes in the CMU Pronouncing Dictionary.

The dictionary writes `canoe` as `K AH0 N UW1`. The digit on each vowel is its stress:
1 for primary, 2 for secondary, 0 for none.
"""

from collections.abc import Mapping, Sequence

type Pronunciation = Sequence[str]
type Pronunciations = Mapping[str, Sequence[Pronunciation]]  # a word can have several

# Pairs of sounds that are easily mistaken for each other. Chosen by hand, then tried on
# WordyBin's own lists, where they flag about 3% of the words.
_CONFUSABLE = frozenset(
    frozenset(pair.split())
    for pair in (
        "B P",
        "D T",
        "G K",
        "V F",
        "Z S",
        "JH CH",
        "ZH SH",
        "SH CH",  # sheep, cheap
        "F TH",
        "S TH",
        "DH TH",  # the two th sounds: this, thin
        "M N",
        "N NG",
        "IH EH",  # pin, pen
        "AA AO",  # cot, caught
        "UH UW",  # look, Luke
    )
)


def _stressed_first(pronunciation: Pronunciation) -> bool:
    stresses = [phoneme[-1] for phoneme in pronunciation if phoneme[-1].isdigit()]
    return stresses[:1] == ["1"]


def stressed_first(pronunciations: Sequence[Pronunciation]) -> bool:
    """Whether a word can be said with its main stress on the first syllable, as `permit` can."""
    return any(_stressed_first(p) for p in pronunciations)


def _without_stress(pronunciation: Pronunciation) -> list[str]:
    return [phoneme.rstrip("012") for phoneme in pronunciation]


def _alike(a: Pronunciation, b: Pronunciation) -> bool:
    if len(a) != len(b):
        return False

    sounds = zip(_without_stress(a), _without_stress(b), strict=True)
    different = [frozenset((x, y)) for x, y in sounds if x != y]
    return len(different) <= 1 and _CONFUSABLE.issuperset(different)


def sound_alike(a: Sequence[Pronunciation], b: Sequence[Pronunciation]) -> bool:
    """Whether two words match, in some pronunciation, but for at most one confusable sound.

    Rhymes (`brain`, `train`) and pairs like `cat` and `cap` do not count, on purpose. If any
    one sound could differ, more than half of WordyBin's own words would get a warning.
    """
    return any(_alike(x, y) for x in a for y in b)
