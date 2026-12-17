# WordyBundles

Themed bundles of five- and three-letter words that pair into names. A sea bundle holding `otter`, `conch`, `cod` and `ray` makes `OtterCod`, `OtterRay`, `ConchCod` and `ConchRay`.

## Bundles

<!-- bundles:start -->

| Bundle | Names | Lint score |
|---|---:|---:|
| [fantasy](bundles/fantasy.txt) | 1,326 | 100% |
| [ocean-adventure](bundles/ocean-adventure.txt) | 1,269 | 100% |
| [sci-fi](bundles/sci-fi.txt) | 1,925 | 100% |
| [winter-holiday](bundles/winter-holiday.txt) | 1,323 | 100% |

<!-- bundles:end -->

The lint score is the share of a bundle's words that the check has no warning about.

## Add a bundle

[Curate a bundle](docs/curating.md) covers choosing the words.

1. Create `bundles/<theme>.txt`, with one lowercase word of five or three letters on each line. The `bundles/` folder holds nothing else. A bundle's name is lowercase letters, digits and hyphens, and `wordybin` is reserved.
2. Run `uv run check-bundles --write-readme` ([install uv](https://docs.astral.sh/uv/getting-started/installation/)). It checks every bundle and updates the table above.
3. Open a pull request with both files. The check runs there too.

If another bundle merges before yours, rebase and run step 2 again. Both pull requests change the table, and a word the bundles share can lower both scores.

### Theme size

A bundle must make at least 1,000 names. Every five-letter word pairs with every three-letter word, so multiply the two counts:

| Five-letter words | Three-letter words | Names |
|---:|---:|---:|
| 100 | 10 | 1,000 |
| 50 | 20 | 1,000 |
| 40 | 25 | 1,000 |

Most themes have few three-letter words, so list those before you choose one. If you are adding words that barely fit, use a wider theme, such as `sea` rather than `fish`.

### Failures and warnings

These fail a bundle:

- a line that is not a lowercase word of five or three letters, including a blank line
- a word listed more than once
- fewer than 1,000 names
- a lint score below 95%, after rounding to a whole percent

These are warnings. Each word with at least one lowers the score:

- **Its main stress is not on the first syllable**, like `canoe`. One pronunciation that has it there is enough, as `permit` does. Names are easier to say when both words start with their main stress.
- **It sounds like another word of the same length in the bundle**, like `plain` and `plane`, or `beach` and `peach`. Someone hearing the name could write down the wrong one. Both words are warned about.
- **It is also in another bundle, or in [WordyBin](https://github.com/petergaultney/wordybin)**. A word should point to one theme. When two bundles share a word, it gets a warning in both.

Stress and sound come from the [CMU Pronouncing Dictionary](http://www.speech.cs.cmu.edu/cgi-bin/cmudict). The check lists any word the dictionary lacks, such as `shoal`, and gives it no warning for stress or sound. Say those aloud and judge them yourself.

## Work on the check

```sh
uv run pytest
uv run mypy .
uv run ruff check && uv run ruff format --check
```
