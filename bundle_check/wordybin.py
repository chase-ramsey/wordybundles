"""WordyBin's own word lists, which every bundle is checked against."""

from importlib.resources import files


def wordybin_words() -> frozenset[str]:
    """The five- and three-letter words WordyBin encodes with.

    WordyBin has no function that returns them, so this reads its undocumented word files.
    """
    words = files("wordybin") / "words"
    lists = [(words / name).read_text(encoding="utf-8") for name in ("512.txt", "threes.txt")]
    return frozenset(word for text in lists for word in text.split())
