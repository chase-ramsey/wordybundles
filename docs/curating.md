# Curate a bundle

How to choose a bundle's words so it passes the check and makes good names. The rules the check enforces are in the [README](../README.md#failures-and-warnings); this guide is about picking words.

## 1. Pick a wide theme

A bundle needs at least 1,000 names, so pick a theme wide enough to fill that with words people know. `sci-fi` works better than `robots`.

Split a wide theme into subgenres, and brainstorm each one in turn. Each subgenre brings different words, and they still belong to the same theme. For `sci-fi`: space and planets, aliens, robots, physics, space opera, cyberpunk, steampunk, post-apocalyptic, space western.

## 2. List three-letter words first

Most themes have far fewer good three-letter words than five-letter ones, so the three-letter count decides the bundle's size. Divide 1,500 names, the target in step 5, by the number of three-letter words. The result is the number of five-letter words the bundle needs (see [Theme size](../README.md#theme-size)).

If you can't find 20 good three-letter words, widen the theme before going further.

## 3. Screen the candidates

Put every candidate in `bundles/<theme>.txt`, one per line, and run `uv run check-bundles`. It warns about each word that would lower the score. Ignore the failure about the README's table for now.

Expect to lose many obvious words to [WordyBin](https://github.com/petergaultney/wordybin). It holds 640 common words, and `sci-fi` lost words such as `robot`, `orbit`, `lunar`, `solar`, `space`, `pilot`, `jet` and `hub` to it. Cut them unless a word is strongly on-theme, such as `skull` in `ocean-adventure`. Keep such a word only if the bundle would still pass with one more warning, because a later bundle that shares a word with yours [lowers both scores](../README.md#failures-and-warnings).

Say aloud each word the check lists as not in the dictionary, such as `kaiju`.

## 4. Cut what reads badly in a name

The check passes these, but they make weak names:

- **Prefixes and fragments**, like `astro` and `hyper`. Keep one only if the theme uses it as a word, as cyberpunk uses `cyber` and `neo`.
- **Plurals**, like `atoms`. Use a singular word of the right length instead, or cut the word.
- **Brands and trademarks**, like `tesla`.
- **Words that belong to a neighbouring theme more than this one**, like `golem` and `hydra` in sci-fi.
- **Acronyms said as letters**, like `dna`.
- **Words few people know.** Someone should recognise both halves of a name without looking them up.

## 5. Aim for about 1,500 names

About 1,500 leaves room to cut a few words later, such as ones a new bundle shares, and stay above 1,000. Don't add strained words to reach a number.

## 6. Order the file and finish

List the five-letter words, then the three-letter words, each in alphabetical order. A reviewer can then find a word quickly. A new word has one correct place, so its diff is one added line.

Then follow [Add a bundle](../README.md#add-a-bundle) from step 2.
