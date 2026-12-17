# Curate a bundle

How to choose a bundle's words so it passes the check with room to spare. The rules the check enforces are in the [README](../README.md#failures-and-warnings); this guide is about picking words.

## 1. Pick a wide theme

A theme needs at least 1,000 names, so pick one wide enough to fill that with words people know. `sci-fi` works better than `robots`.

Split a wide theme into subgenres or facets, and brainstorm each one in turn. Every facet brings different words, and they still belong to the same theme. For `sci-fi`: space and planets, aliens, robots, physics, space opera, cyberpunk, steampunk, post-apocalyptic, space western.

## 2. List three-letter words first

Most themes have far fewer good three-letter words than five-letter ones, so the three-letter count decides the bundle's size. A bundle needs at least `1,000 ÷ threes` five-letter words (see [Theme size](../README.md#theme-size)).

If you can't find 20 good three-letter words, widen the theme before going further.

## 3. Screen the candidates

Put every candidate in `bundles/<theme>.txt`, one per line, and run `uv run check-bundles`. It warns about each word that would lower the score. Ignore the failure about the README's table for now.

Expect to lose many obvious words to [WordyBin](https://github.com/petergaultney/wordybin). It holds 640 common words, and `sci-fi` lost `robot`, `orbit`, `lunar`, `solar`, `space`, `pilot`, `jet` and `hub` to it. Drop those rather than accept the warning. Later bundles may share a few words with yours, and each shared word lowers the score of both bundles.

Say aloud each word the check lists as not in the dictionary, such as `kaiju`. The check can't tell where its stress falls or whether it sounds like another word in the bundle.

## 4. Cut what reads badly in a name

The check passes these, but they make weak names:

- **Prefixes and fragments**, like `astro`, `hyper` and `neo`. Keep one only if it is used as a word in the theme (`neo` in cyberpunk).
- **Plurals**, like `ogres`. Use the singular.
- **Brands and trademarks**, like `tesla`.
- **Words that belong to a neighbouring theme more than this one**, like `golem` and `hydra` in sci-fi. A word should point to one theme.
- **Acronyms said as letters**, like `ufo`.
- **Words few people know.** Someone should recognise both halves of a name without looking them up.

## 5. Size it with headroom

Stop when the bundle passes 1,000 names comfortably and every word earns its place. Don't add strained words to reach a number. `sci-fi` has 57 five-letter and 36 three-letter words, which make 2,052 names.

## 6. Order the file and finish

List the five-letter words, then the three-letter words, each in alphabetical order. A reviewer can then see the size at a glance and spot repeats.

Then follow [Add a bundle](../README.md#add-a-bundle) from step 2.
