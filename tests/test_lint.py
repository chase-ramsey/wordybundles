import cmudict
import pytest
from words import filler

from bundle_check.__main__ import wordybin_words
from bundle_check.lint import Bundle, check, check_all, failures, parse

SAID = cmudict.dict()


def test_parse_keeps_the_order_of_the_words() -> None:
    assert parse("sea", "coral\neel\n") == Bundle("sea", ("coral", "eel"))


@pytest.mark.parametrize(
    "line", ["kelp", "Coral", "eel ", "", "c0ral", "coral eel", "otter\x1ceel"]
)
def test_a_malformed_word_fails(line: str) -> None:
    report = check(parse("sea", f"coral\n{line}\neel\n"), {}, SAID)

    assert report.bundle.words == ("coral", "eel")
    assert f"line 2: {line!r} is not five or three lowercase letters" in failures(report, 0)


def test_a_duplicate_word_fails_and_counts_once() -> None:
    report = check(parse("sea", "coral\neel\ncoral\n"), {}, SAID)

    assert report.bundle.name_count == 1
    assert "coral is listed more than once" in failures(report, 0)


def test_too_few_names_fails() -> None:
    report = check(Bundle("sea", filler(30, 10)), {}, SAID)

    assert report.bundle.name_count == 300
    assert failures(report, 0) == ("300 names, fewer than 1,000",)


def test_exactly_enough_names_passes() -> None:
    assert failures(check(Bundle("sea", filler(50, 20)), {}, SAID), 100) == ()


def test_one_word_in_seventy_stressed_late_scores_99() -> None:
    report = check(Bundle("sea", ("canoe", *filler(49, 20))), {}, SAID)

    assert len(report.bundle.words) == 70
    assert report.warnings == {"canoe": ("main stress is not on the first syllable",)}
    assert report.score == 99


def test_a_score_below_the_minimum_fails() -> None:
    report = check(Bundle("sea", ("canoe", *filler(49, 20))), {}, SAID)

    assert failures(report, 99) == ()
    assert failures(report, 100) == ("lint score 99%, below 100%",)


@pytest.mark.parametrize(("clean", "score"), [(199, 100), (181, 91), (179, 90)])
def test_a_score_on_a_half_rounds_up(clean: int, score: int) -> None:
    late = tuple(f"late{i}" for i in range(200 - clean))
    bundle = Bundle("sea", (*late, *(f"word{i}" for i in range(clean))))

    assert check(bundle, {"late": frozenset(late)}, {}).score == score


def test_words_that_sound_alike_are_both_warned() -> None:
    report = check(Bundle("sky", ("plain", "plane", "eel")), {}, SAID)

    assert report.warnings == {
        "plain": ("sounds like plane",),
        "plane": ("sounds like plain",),
    }


def test_words_of_different_lengths_are_not_compared() -> None:
    assert check(Bundle("sea", ("which", "wit", "whale", "wail", "see")), {}, SAID).warnings == {}
    assert check(Bundle("sea", ("night", "nit", "knead", "kneed")), {}, SAID).warnings.keys() == {
        "knead",
        "kneed",
    }


def test_a_wordybin_word_lowers_the_score() -> None:
    (report,) = check_all([Bundle("sea", ("beach", "otter"))], wordybin_words(), SAID)

    assert report.warnings == {"beach": ("also in wordybin",)}
    assert report.score == 50


def test_a_bundle_named_wordybin_does_not_hide_wordybins_words() -> None:
    sea, _ = check_all(
        [Bundle("sea", ("beach",)), Bundle("wordybin", ("otter",))], wordybin_words(), SAID
    )

    assert sea.warnings == {"beach": ("also in wordybin",)}


def test_a_word_in_two_bundles_is_warned_in_both() -> None:
    sea, river = check_all(
        [Bundle("sea", ("otter", "eel")), Bundle("river", ("otter", "fen"))], frozenset(), SAID
    )

    assert sea.warnings == {"otter": ("also in river",)}
    assert river.warnings == {"otter": ("also in sea",)}


def test_a_word_not_in_the_dictionary_is_unchecked_without_a_warning() -> None:
    report = check(Bundle("sea", ("shoal", "otter")), {}, SAID)

    assert report.unchecked == ("shoal",)
    assert report.warnings == {}
    assert report.score == 100


def test_an_unchecked_word_is_still_warned_for_overlap() -> None:
    report = check(Bundle("sea", ("shoal",)), {"river": frozenset({"shoal"})}, SAID)

    assert report.unchecked == ("shoal",)
    assert report.warnings == {"shoal": ("also in river",)}


def test_wordybins_lists_are_read_in_full() -> None:
    words = wordybin_words()

    assert sum(len(word) == 5 for word in words) == 512
    assert sum(len(word) == 3 for word in words) == 128
    assert {"actor", "zebra", "ace", "zoo"} <= words
