# Blackboard reading style

[Open Abel–Ruffini](https://ewallt.github.io/interactive-lessons/illustrated-readings/abel-ruffini/blackboard/) · [Editable boards](boards.json) · [Original illustrated version](../README.md)

Use this style for a self-paced mathematical argument on a portrait phone. All the writing on a board appears together. The board stays fixed in appearance. No changing pictures, narration, timers or progressive reveals.

## Decide what belongs together

**One board holds one logical step.** Start with the thought a reader should take away. Keep a question with its answer, a calculation with its justification, or a claim with the example that makes it clear. Stop before the next distinct question. Empty space is useful. Give a single observation a board when it deserves a pause.

For an existing reading, preserve words, order, notation and emphasis. Regroup adjacent blocks within their original section. The Abel–Ruffini example turns 144 blocks into 73 boards in 14 sections. Those counts describe this proof only.

- [Board 12](https://ewallt.github.io/interactive-lessons/illustrated-readings/abel-ruffini/blackboard/#12) joins original slides 23–24. The kernel, quotient and coset interpretation answer one question about restriction.
- [Board 25](https://ewallt.github.io/interactive-lessons/illustrated-readings/abel-ruffini/blackboard/#25) keeps slides 48–50 together so the two multiplication orders can be compared.
- [Board 26](https://ewallt.github.io/interactive-lessons/illustrated-readings/abel-ruffini/blackboard/#26) lets slide 51 stand alone. The return to the cubic example deserves a pause.

## Visual and interaction conventions

The board is a charcoal-green CSS gradient with subtle grain, a wooden tray and two pieces of chalk. Use warm white Georgia for statements, a smaller system sans serif for explanations, pale yellow italics for verbal stress and pale blue for mathematics. Underline a few pivotal displayed results. Avoid embellishments that compete with the proof.

The board uses the available height and caps width at 590 px. The normal body scale is 4.7% of viewport width, bounded at 17–23 px. The reader reduces oversized formulas and tries smaller type on tall boards. Vertical scrolling remains available. If a board regularly needs scrolling, first check for a natural split or a long expression that should break at an operator.

Tap left or right, swipe horizontally, use the arrows or press the keyboard arrow keys. Home and End jump to the endpoints. The section name and counter open separate jump lists. Append a one-based board number such as `#12` to a fresh link. Where local storage is available, reopening the plain URL resumes at the last board.

## Author another reading

Copy the template and builder to a new directory. Use this book’s JSON as the example. Supply a new title, browserTitle and unique lowercase hyphenated storage key. Keep the new output separate from this proof.

1. In [boards.json](boards.json), each part has a name and ordered boards. Each board has a density and ordered blocks. Use an empty string for ordinary spacing, `airy` for a short thought or `dense` for connected reasoning needing more space.
2. Number block IDs continuously from 1 across the book. Each block has a head and optional support. Both are arrays of tokens. Preserve spaces between tokens. Use ordinary strings for prose and `{"em":"central phrase"}` for stress.
3. For mathematics supply both the original text and TeX. Example: `{"raw":"G₀/H ≅ J","tex":"G_0/H \\cong J","display":true}`. Omit display for inline mathematics. The builder places displayed expressions on their own line. The top-level underline list contains **block IDs**, not board numbers. Use an empty list when there are none.
4. Review the TeX against the original notation. The raw spelling supports text checks but cannot prove that the displayed formula means the same thing. Inspect the longest boards at 320, 375, 390 and 430 px widths and in a short phone window. Test swipes and reopening on the intended device.

## Reproduce this edition

The original wording is in [Abel-Ruffini.xml](../Abel-Ruffini.xml). The finished grouping and math markup in boards.json were recovered from the published page. Edit this source for blackboard revisions. The [template](reader.template) holds the UI, CSS and navigation. The [builder](build.cjs) renders KaTeX HTML and MathML and embeds the fonts and license. The resulting HTML runs offline.

From this directory with Node.js 24 and npm, run

```sh
npm install --no-save --package-lock=false --ignore-scripts katex@0.16.22 jsdom@26.1.0
node build.cjs preview.html
node verify.cjs
```

The [verification script](verify.cjs) checks byte identity with index.html, all 144 original text blocks and their sections, 382 math expressions, traversal and jump controls. It uses a simulated DOM. It does not measure visual layout. For a new reading, replace the reference text and expected counts and review the first preview before freezing a new reference. Never replace the published file just to pass a comparison.
