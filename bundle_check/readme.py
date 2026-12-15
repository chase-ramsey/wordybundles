"""The README's table of bundles, kept between two marker comments."""

from collections.abc import Sequence
from urllib.parse import quote

from .lint import Report

START = "<!-- bundles:start -->"
END = "<!-- bundles:end -->"


def _table(reports: Sequence[Report]) -> str:
    if not reports:
        return "None yet."

    rows = [
        f"| [{r.bundle.name}](bundles/{quote(r.bundle.name)}.txt) | {r.bundle.name_count:,} | {r.score}% |"
        for r in sorted(reports, key=lambda r: r.bundle.name)
    ]
    return "\n".join(["| Bundle | Names | Lint score |", "|---|---:|---:|", *rows])


def with_table(readme: str, reports: Sequence[Report]) -> str:
    """*readme* with the text between its markers replaced by a table of *reports*.

    Raises ValueError when the markers are missing, rather than guess where the table goes.
    """
    before, start, rest = readme.partition(START)
    _, end, after = rest.partition(END)
    if not start or not end:
        raise ValueError(f"no {START} and {END} lines to put the table of bundles between")

    return f"{before}{START}\n\n{_table(reports)}\n\n{END}{after}"
