import cmudict
import pytest

from bundle_check.sounds import sound_alike, stressed_first

SAID = cmudict.dict()


@pytest.mark.parametrize("word", ["coral", "eel", "permit"])  # `permit` the noun
def test_stressed_first(word: str) -> None:
    assert stressed_first(SAID[word])


@pytest.mark.parametrize("word", ["canoe", "hotel"])
def test_stressed_later(word: str) -> None:
    assert not stressed_first(SAID[word])


@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("plain", "plane"),
        ("beach", "peach"),
        ("sheep", "cheap"),
        ("thick", "sick"),
        ("sun", "sum"),
        ("pin", "pen"),
    ],
)
def test_sound_alike(a: str, b: str) -> None:
    assert sound_alike(SAID[a], SAID[b])
    assert sound_alike(SAID[b], SAID[a])


@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("brain", "train"),  # a rhyme
        ("cat", "cap"),
        ("light", "right"),
        ("bat", "pad"),  # two confusable sounds, b/p and t/d
        ("eel", "eels"),  # one sound more
    ],
)
def test_sound_distinct(a: str, b: str) -> None:
    assert not sound_alike(SAID[a], SAID[b])
