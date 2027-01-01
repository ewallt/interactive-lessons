# Illustrated reader implementation

[Published reader](https://ewallt.github.io/interactive-lessons/cross/presentation/) · E. J. Waggoner, *The Meaning of the Cross* · 130 slides

The editable files live in `Cross-Presentation-Source.zip`. Obtain the package from the project owner for a new build. The deployed `cross/presentation/index.html` is generated output. It contains the entire reader and all paintings and also works offline.

## Source package

| File | Function |
|---|---|
| `presentation.xml` | Approved text, structure and provenance in reading order |
| `boundaries.json` | One-based opening and conceptual starts |
| `sizes.json` | Heading size overrides keyed by one-based slide number, in container width units (cqw) |
| `header.html` | Opening HTML, visible title, CSS, mask and start of picker label |
| `theme/` | Optimized WebPs and the original painting inventory |
| `optimize.sh` | Optional conversion from the separate master collection |
| `build.py` | Generates markup, picker, image data and runtime arrays |
| `reader.js` | Assigns paintings on load and handles navigation |
| `expected.json`, `test.py` | Independent painting starts and browser checks. Neither ships in the page. |
| `README.md`, `index.html` | Package instructions and ready-to-open output |

## Content contract

A slide from the first section, with its enclosing metadata omitted for brevity.

```xml
<slide id="slide001" passage="1" refs="p01.s01 p01.s02" role="question">
  <headline>“Why is it that ‘<em>without shedding of blood</em> is no remission’?</headline>
  <support>Why could not God save men without Christ dying?”</support>
</slide>
```

The builder walks every `slide` under `presentation/section` in document order. It writes an `article` with the original ID, `data-refs` and a one-based numeric label. Use unique, attribute-safe IDs and space-separated sentence references. One headline maps to `h2`, optional support to `p`, and inline `em` to italics. Use trusted XML with plain text and `em` only. Keep visible omissions and punctuation in the text.

Section headings, legacy `artworkGroup`, passage numbers, roles and `suppliedEmphasis` remain XML metadata. The reader does not style them separately. The XML's source and selection references document provenance. The build does not load those upstream files.

## Theme and timing

The builder sorts `theme/*.webp` lexically, groups stems by first character and embeds each image once as a data URL. Keep A1–A3 morning, B1–B3 amber, C1–C3 golden, D1–D3 blue and E1–E4 violet. A1 is initially visible. The CSS applies the wash at display time.

`boundaries.json` must be strictly increasing, begin at 1 and stay within the slide count. At startup, each run ends just before the next start, or on the last slide. Advance one family per run, cycling A through E. For a run of N slides:

1. Set K to `max(1, Math.round(N / 4.5))`.
2. Allocate `floor(N / K)` slides to each painting and one extra to each of the first `N % K` paintings.
3. Take the next painting from that family's own circular sequence for each allocation. Resume that position when the family returns.

The result is a fixed painting ID per slide. Slides 9–15 split 4 + 3 between C1 and C2. Slide 16 starts D1. Slide 46 resumes C at C3. The expected table is solely a test fixture.

## Navigation

The horizontal scroll track snaps to full-width articles. The active index is rounded scroll offset divided by track width, clamped to the ends. Images are siblings of the track and stay fixed. Only an ID change switches the visible image.

A left or right half tap moves back or forward. A cancelled pointer or horizontal movement over 10 px suppresses the tap. Arrow keys work outside the picker. Tapping the counter opens a native select with zero-based values and numbered text previews. Scrolls and jumps update the counter, selection and painting from the same index.

## Build, check and deploy

Run from the extracted package directory. Python 3.10+ and its standard library suffice for the build. The included theme is ready to use.

```sh
python3 build.py
# For tests, install Playwright and point CHROME at a Chromium executable.
python3 -m pip install playwright
export CHROME=/path/to/chromium
python3 test.py
```

Only to regenerate assets, run `sh optimize.sh /path/to/Mediterranean-Countryside.zip` before building. It requires unzip and ImageMagick's convert. It fits PNGs within 740 × 1110 without enlargement and encodes WebP at quality 78. It uses the first two filename characters as IDs and leaves unrelated WebPs in place. Check for collisions and stale files.

For an authorized release, publish only the generated `index.html` to the intended GitHub Pages directory in `ewallt/interactive-lessons` on `main`. The existing study occupies `cross/presentation/`. Preserve earlier versions and use a separate path for another study. After Pages deploys, run `python3 test.py live` against the configured URL. It compares served bytes with the local build.

Local tests check content and layout at widths 375, 430 and 390 px. At 390 px they also check all slides forward, backward and in shuffled order, plus taps, endpoints and representative swipes. Live mode uses 390 px. These are Chromium simulations. Review typography and gestures in iPhone Safari too.

## Another article with the same paintings

1. Copy the package to a new working directory. Keep the theme and reader. Replace the XML, update its provenance, and change both the page title and visible header in `header.html`. XML title and author do not populate them. Keep the shared `waggoner-portrait` ID unless updating the CSS and JavaScript together.
2. Replace the boundary list. Do not enter periodic refreshes. Reset `sizes.json` to `{}` and review the separate slide 5 CSS override. Inspect long headings and the 490 px maximum reader width before adding exceptions.
3. Prepare independent expected starts. Adapt `test.py` for the slide count, appearance and distinct image counts, sample slide numbers, swipe and tap cases, and new URL. The current checks assume 130 slides, 32 appearances and 16 distinct paintings. They use a writable `/tmp` and default to `/tmp/chromium` unless CHROME is set.
4. Build, test and review the new article locally. Publish to its own folder when authorized and verify the live copy.
