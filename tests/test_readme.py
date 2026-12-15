from pathlib import Path

import pytest

from bundle_check.lint import MINIMUM_NAMES, MINIMUM_SCORE, Bundle, Report
from bundle_check.readme import END, START, with_table

README = f"# Title\n\nBefore.\n\n{START}\nold\n{END}\n\nAfter.\n"
REPORTS = (
    Report(Bundle("sea", ("coral", "otter", "eel")), {"coral": ("also in wordybin",)}, ()),
    Report(Bundle("bakery", ("bagel", "rye")), {}, ()),
)


def test_the_table_lists_each_bundle_by_name_with_its_names_and_score() -> None:
    assert (
        with_table(README, REPORTS)
        == f"""# Title

Before.

{START}

| Bundle | Names | Lint score |
|---|---:|---:|
| [bakery](bundles/bakery.txt) | 1 | 100% |
| [sea](bundles/sea.txt) | 2 | 67% |

{END}

After.
"""
    )


def test_writing_the_table_twice_changes_nothing() -> None:
    once = with_table(README, REPORTS)

    assert with_table(once, REPORTS) == once


def test_a_name_with_a_space_still_links() -> None:
    table = with_table(README, (Report(Bundle("deep sea", ("coral", "eel")), {}, ()),))

    assert "| [deep sea](bundles/deep%20sea.txt) | 1 | 100% |" in table


def test_no_bundles() -> None:
    assert f"{START}\n\nNone yet.\n\n{END}" in with_table(README, ())


@pytest.mark.parametrize("readme", ["# Title\n", f"{START}\n", f"{END}\n{START}\n"])
def test_missing_markers_are_refused(readme: str) -> None:
    with pytest.raises(ValueError, match="bundles:start"):
        with_table(readme, REPORTS)


def test_the_curators_guide_states_the_minimums_the_check_uses() -> None:
    guide = (Path(__file__).parent.parent / "README.md").read_text(encoding="utf-8")

    assert f"fewer than {MINIMUM_NAMES:,} names" in guide
    assert f"a lint score below {MINIMUM_SCORE}%" in guide
