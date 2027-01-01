# Illustrated reading design

Public design reference · v0.4 · [The Meaning of the Cross](https://ewallt.github.io/interactive-lessons/cross/presentation/)

## Reading experience

A quiet portrait reader gives one thought room to breathe. Keep the title and slide counter in a small header. Tap the counter for direct selection. Use swipes, taps on either half, or arrow keys. Stop at each end. Keep the artwork stationary as the words move.

Use a cream background (#FCF7E9), dark serif headlines (#153649), italic ochre emphasis (#965B19) and smaller supporting text. Keep the exact nonlinear CSS mask in `header.html`. The painting starts faintly behind the header and reaches full color at the foot. Check that subjects survive a centered portrait crop and remain recognizable in the lower third.

## Editorial choices

Preserve wording, punctuation, attribution, marked omissions and source references. Keep editorial headings out of the reading text. Give each slide one intelligible thought. Aim for 25–30 words, splitting a longer thought at a natural pause before shrinking type. Repeat a sentence reference across slides when needed. Read adjacent slides together to check pronouns, quoted objections and their answers.

### Display convention

Keep original case and omission markers in the source XML. At build time, capitalize the first letter of each slide after opening punctuation. Hide leading and trailing omission markers, including those just before closing quotes. Keep the quotes and other punctuation. Use a plain ellipsis for internal cuts, as in “God so loved the world… but have everlasting life.” Both readers apply this rule in `display.py`.

## Two kinds of visual change

- **Periodic refresh.** Change scenery roughly every four or five slides while preserving atmosphere. A warm olive grove can give way to a sunlit vineyard. An almost mirrored copy offers little variety.
- **Conceptual transition.** Mark the first slide of a new argument or direction. A noticeably cooler or darker palette can signal a new beginning. Each transition restarts the timing. A quotation or section heading alone does not require a change.

Choose paintings for their shared light and mood. They need not depict the text. Reuse the ordered theme across articles. Keep the watermark out of the originals.

| Family | Atmosphere | Painting order |
|---|---|---|
| A | Soft morning greens | Meadow mist, pear blossom, willow brook |
| B | Warm amber | Dawn lake, terracotta steps, harvest light |
| C | Golden foliage | Olive grove, vineyard, olive branch |
| D | Cool blues | Mountain lake, limestone cove, cascades |
| E | Violet shadows | Lavender rows, wisteria lane, ridges, harbor reflections |

## Reference sequence for this article

Only the first slide in each row goes into `boundaries.json`. The other starts are computed refreshes. Compare the result with [the implementation guide](Cross-Implementation.md) and the package's `expected.json`.

| Slides | Painting starts |
|---|---|
| 1–2 | 1 A1 |
| 3–8 | 3 B1 |
| 9–15 | 9 C1 · 13 C2 |
| 16–18 | 16 D1 |
| 19–26 | 19 E1 · 23 E2 |
| 27–38 | 27 A2 · 31 A3 · 35 A1 |
| 39–45 | 39 B2 · 43 B3 |
| 46–57 | 46 C3 · 50 C1 · 54 C2 |
| 58–64 | 58 D2 · 62 D3 |
| 65–89 | 65 E3 · 70 E4 · 74 E1 · 78 E2 · 82 E3 · 86 E4 |
| 90–95 | 90 A2 |
| 96–105 | 96 B1 · 101 B2 |
| 106–112 | 106 C3 · 110 C1 |
| 113–121 | 113 D1 · 118 D2 |
| 122–130 | 122 E1 · 127 E2 |

The opening, 14 conceptual changes and 17 refreshes give 32 appearances across 130 slides. The comparison of Jeremiah and Paul continues through the refresh at 13. The inference about the whole earth begins at 16. Slide 18 bridges to the misconception at 19. The seed, bee and tree share one principle, so slides 65–89 stay violet across section breaks. The argument turns to the cross before Calvary at 106 and to the reader's participation at 113.

Check that moving backward or jumping directly restores the same painting. Inspect the warmth of B against C, the shift from C to D at 16 and the violet repeats at 82 and 86.
