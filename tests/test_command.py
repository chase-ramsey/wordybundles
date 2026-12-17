from pathlib import Path

import pytest
from words import filler

from bundle_check.__main__ import main
from bundle_check.readme import END, START


class Repo:
    def __init__(self, root: Path) -> None:
        self.bundles = root / "bundles"
        self.readme = root / "README.md"
        self.bundles.mkdir()
        self.readme.write_text(f"# Title\n\n{START}\n{END}\n")

    def add(self, name: str, *words: str) -> None:
        (self.bundles / name).write_text("".join(f"{word}\n" for word in words))

    def check(self, *options: str) -> int:
        return main([str(self.bundles), "--readme", str(self.readme), *options])


@pytest.fixture
def repo(tmp_path: Path) -> Repo:
    return Repo(tmp_path)


def test_a_good_bundle_passes_once_the_readme_lists_it(
    repo: Repo, capsys: pytest.CaptureFixture[str]
) -> None:
    repo.add("sea.txt", *filler(50, 20))

    assert repo.check() == 1
    assert "run `uv run check-bundles --write-readme`" in capsys.readouterr().out

    assert repo.check("--write-readme") == 0
    assert "| [sea](bundles/sea.txt) | 1,000 | 100% |" in repo.readme.read_text()

    assert repo.check() == 0
    assert "sea: 1,000 names, lint score 100%" in capsys.readouterr().out


def test_a_bad_bundle_fails_even_when_the_readme_is_written(
    repo: Repo, capsys: pytest.CaptureFixture[str]
) -> None:
    repo.add("sea.txt", *filler(30, 10))

    assert repo.check("--write-readme") == 1
    assert repo.check() == 1
    assert "sea: 300 names" in capsys.readouterr().out


def test_a_score_below_the_minimum_fails(repo: Repo, capsys: pytest.CaptureFixture[str]) -> None:
    overlap = ("actor", "beach", "brain", "coast", "crane", "grain", "zebra", "mango")
    repo.add("sea.txt", *overlap, *filler(42, 20))

    assert repo.check("--write-readme") == 1
    assert "lint score 89%, below 90%" in capsys.readouterr().out


def test_a_readme_without_markers_fails_and_is_left_alone(repo: Repo) -> None:
    repo.add("sea.txt", *filler(50, 20))
    repo.readme.write_text("# Title\n")

    assert repo.check("--write-readme") == 1
    assert repo.readme.read_text() == "# Title\n"


def test_a_missing_readme_fails(repo: Repo) -> None:
    repo.add("sea.txt", *filler(50, 20))
    repo.readme.unlink()

    assert repo.check("--write-readme") == 1
    assert not repo.readme.exists()


@pytest.mark.parametrize(
    "name", ["notes.md", "wordybin.txt", "deep sea.txt", "Ocean.txt", "a|b.txt"]
)
def test_a_file_that_cannot_be_a_bundle_fails(
    repo: Repo, capsys: pytest.CaptureFixture[str], name: str
) -> None:
    repo.add("sea.txt", *filler(50, 20))
    repo.check("--write-readme")
    repo.add(name, "coral")

    assert repo.check() == 1
    assert name in capsys.readouterr().out


def test_a_folder_named_like_a_bundle_fails(repo: Repo, capsys: pytest.CaptureFixture[str]) -> None:
    repo.add("sea.txt", *filler(50, 20))
    repo.check("--write-readme")
    (repo.bundles / "themes.txt").mkdir()

    assert repo.check() == 1
    assert "themes.txt is not a .txt bundle file" in capsys.readouterr().out


def test_hidden_files_are_ignored(repo: Repo) -> None:
    repo.add("sea.txt", *filler(50, 20))
    repo.add(".DS_Store")

    assert repo.check("--write-readme") == 0


def test_losing_every_bundle_fails_once_the_readme_lists_one(repo: Repo) -> None:
    repo.add("sea.txt", *filler(50, 20))
    assert repo.check("--write-readme") == 0

    repo.bundles.rename(repo.bundles.with_name("moved"))
    assert repo.check() == 1

    repo.bundles.mkdir()
    assert repo.check() == 1


def test_a_file_given_as_the_folder_is_refused_and_the_readme_left_alone(repo: Repo) -> None:
    repo.add("sea.txt", *filler(50, 20))
    repo.check("--write-readme")
    before = repo.readme.read_text()

    with pytest.raises(SystemExit) as stopped:
        main([str(repo.bundles / "sea.txt"), "--readme", str(repo.readme), "--write-readme"])

    assert stopped.value.code == 2
    assert repo.readme.read_text() == before


def test_a_repo_with_no_bundles_yet_passes(repo: Repo) -> None:
    assert repo.check("--write-readme") == 0

    repo.bundles.rmdir()
    assert repo.check() == 0


def test_a_missing_folder_never_empties_the_table(repo: Repo) -> None:
    repo.add("sea.txt", *filler(50, 20))
    repo.check("--write-readme")
    before = repo.readme.read_text()
    repo.bundles.rename(repo.bundles.with_name("moved"))

    with pytest.raises(SystemExit):
        repo.check("--write-readme")

    assert repo.readme.read_text() == before
