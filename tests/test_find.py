from pathlib import Path

import pytest

from bundle_check.find import main, unused_words

SAID = {
    "coral": [["K", "AO1", "R", "AH0", "L"]],
    "canoe": [["K", "AH0", "N", "UW1"]],
    "abbey": [["AE1", "B", "IY0"]],
    "eel": [["IY1", "L"]],
    "ash": [["AE1", "SH"]],
    "kelp": [["K", "EH1", "L", "P"]],
    "o'neil": [["OW0", "N", "IY1", "L"]],
    "ma'am": [["M", "AE1", "M"]],
}


def test_lists_five_letter_words_then_three_letter_words_each_in_order() -> None:
    assert unused_words(SAID, {}) == ("abbey", "coral", "ash", "eel")


def test_leaves_out_taken_words() -> None:
    assert unused_words(SAID, {"sea": {"coral", "eel"}}) == ("abbey", "ash")


def test_leaves_out_words_stressed_later() -> None:
    assert "canoe" not in unused_words(SAID, {})


@pytest.mark.parametrize("word", ["kelp", "o'neil", "ma'am"])
def test_leaves_out_what_is_not_a_bundle_word(word: str) -> None:
    assert word not in unused_words(SAID, {})


def test_the_command_leaves_out_bundle_and_wordybin_words(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    (tmp_path / "sea.txt").write_text("coral\neel\n")
    (tmp_path / ".draft.txt").write_text("abbey\n")  # hidden, so not a bundle

    assert main([str(tmp_path)]) == 0
    listed = capsys.readouterr().out.split()

    assert "abbey" in listed and "ash" in listed
    assert "coral" not in listed and "eel" not in listed  # in the bundle
    assert "beach" not in listed and "ace" not in listed  # in WordyBin
    assert "canoe" not in listed  # stressed later


def test_the_command_can_list_one_length(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main([str(tmp_path), "--length", "3"]) == 0
    listed = capsys.readouterr().out.split()

    assert "ash" in listed
    assert {len(word) for word in listed} == {3}


def test_the_command_fails_on_a_missing_folder(tmp_path: Path) -> None:
    with pytest.raises(SystemExit) as raised:
        main([str(tmp_path / "nope")])

    assert raised.value.code == 2
