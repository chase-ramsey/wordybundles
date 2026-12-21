# Curate a bundle

How to choose a bundle's words so it passes the check and makes good names. The rules the check enforces are in the [README](../README.md#failures-and-warnings); this guide is about picking words.

## 1. Pick a wide theme

A bundle needs long lists of both five- and three-letter words (step 2), so pick a theme wide enough to fill both with words people know. `sci-fi` works better than `robots`, and `spooky` better than `gothic-horror`, whose strongest words `fantasy` and WordyBin already hold.

Split a wide theme into subgenres, and brainstorm each one in turn. Each subgenre brings different words, and they still belong to the same theme. For `sci-fi`: space and planets, aliens, robots, physics, space opera, cyberpunk, steampunk, post-apocalyptic, space western. For `spooky`: gothic, Halloween, haunted houses, graveyards, witches, classic monsters.

## 2. Size each list

Aim for 80 to 100 five-letter words and at least 25 three-letter words. Each half of a name is drawn from its own list of words, so the length of each list decides how soon a word comes back. The number of names does not: 50 five-letter and 30 three-letter words make 1,500 names, but 20 names from them repeat a five-letter word 99% of the time ([Choose how many bundles](../README.md#choose-how-many-bundles)). Past 100 five-letter words, most themes run out of good ones. Don't add strained words to reach a number.

Most themes have far fewer good three-letter words than five-letter ones, so find those first. If you can't reach both targets with words that fit, widen the theme before going further.

## 3. Find words

- **Read every unused three-letter word.** `uv run find-words --length 3` lists the three-letter words in the [CMU Pronouncing Dictionary](http://www.speech.cs.cmu.edu/cgi-bin/cmudict) that are stressed on the first syllable and that no bundle or WordyBin holds. There are about 1,200, and reading them all finds words a brainstorm misses: `spooky` gained `caw`, `pew`, `tor` and `lid` this way.
- **Brainstorm each subgenre** from step 1. This finds most five-letter words.
- **Search the five-letter list** with `uv run find-words --length 5 | grep <pattern>`. It is too long to read, about 13,000 words and mostly surnames and acronyms, and searching it is slow going: the 261 words that start with `cr`, `gh` or `sh` gave `spooky` one word its brainstorm missed, `croak`.

## 4. Screen the candidates

Put every candidate in `bundles/<theme>.txt`, one per line, and run `uv run check-bundles`. It warns about each word that would lower the score. Ignore the failure about the README's table for now.

Expect to lose many obvious words to [WordyBin](https://github.com/petergaultney/wordybin). It holds 640 common words, and `sci-fi` lost words such as `robot`, `orbit`, `lunar`, `solar`, `space`, `pilot`, `jet` and `hub` to it. Cut them unless a word is strongly on-theme, such as `skull` in `ocean-adventure`. Keep such a word only if the bundle would still pass with one more warning, because a later bundle that shares a word with yours [lowers both scores](../README.md#failures-and-warnings).

Say aloud each word the check lists as not in the dictionary, such as `kaiju`.

## 5. Cut what reads badly in a name

The check passes these, but they make weak names:

- **Prefixes and fragments**, like `astro` and `hyper`. Keep one only if the theme uses it as a word, as cyberpunk uses `cyber` and `neo`.
- **Plurals**, like `atoms`. Use a singular word of the right length instead, or cut the word. Keep a plural that is the usual way to say the word, like `moors` and `woods` in `spooky`.
- **Brands and trademarks**, like `tesla`.
- **Words that belong to a neighbouring theme more than this one**, like `golem` and `hydra` in sci-fi.
- **Acronyms said as letters**, like `dna`.
- **Words few people know.** Someone should recognise both halves of a name without looking them up.

## 6. Order the file and finish

List the five-letter words, then the three-letter words, each in alphabetical order. A reviewer can then find a word quickly. A new word has one correct place, so its diff is one added line.

Then follow [Add a bundle](../README.md#add-a-bundle) from step 2.
