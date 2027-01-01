# Illustrated readings

Start here for an editorial assignment, an independent build or a designer handoff. The files on main are the shared project record. For an experiment, both builders use one exact commit. No private chat, ZIP file or account on a particular AI service is needed.

## Current decision and next action

Tom wants identical output from identical approved inputs. The initial kit is ready for **independent review by Claude**. Check whether the files and instructions suffice and reproduce the control below in temporary storage. Report gaps to Tom. Leave the repository unchanged. Wait for agreement on the trial revision before either service builds The Victory with this kit.

| Reading | Slides | State and next action |
| --- | ---: | --- |
| [God Made Manifest in Christ](readings/god-made-manifest/) | 68 | [Published control](../god-made-manifest/index.html). Rebuild and compare. |
| [The Victory](readings/the-victory/) | 40 | Content approved. First blind trial after review. |
| [God With Us](readings/god-with-us/) | 43 | Content approved. Await production assignment. |
| [It is Finished](readings/it-is-finished/) | 53 | Content approved. Await production assignment. |

The last three are selections from *The Desire of Ages*. Only their inputs are being shared. No new reader has been released. [The Meaning of the Cross](../cross/presentation/index.html) and [Stored with Fire](../stored-with-fire/index.html) remain published design references. Their editable historical builds are outside this kit. The [initial planning brief](Illustrated-Readings-Claude-Planning.md) describes the situation before migration.

## Independent build check

Use a clean checkout of [the repository](https://github.com/ewallt/interactive-lessons). For a read-only review, local files in a temporary directory are fine. From the repository root run the following with CPython 3.12 and Git. Building requires only the standard library.

```sh
git rev-parse HEAD
git status --short
out=$(mktemp -d)
python3 -B illustrated-readings/kit/build.py god-made-manifest "$out/control.html"
cmp "$out/control.html" god-made-manifest/index.html
```

The control is 4,229,632 bytes. SHA-256 is `cc8a8d88129cba0f574e476f29b852eef3a97ac826235b7a5a46dfdb036f01c3`. The published file is the acceptance fixture. Never replace it to make the comparison pass.

For browser validation use Python Playwright and Chromium. In a separate virtual environment, install with `python3 -m pip install playwright` and `python3 -m playwright install chromium`, or set CHROME to an existing Chromium executable. Run:

```sh
python3 -B illustrated-readings/kit/check.py god-made-manifest "$out/control.html"
```

The check compares text, emphasis and references with the formatted XML, tests layout at 320, 375, 430 and 390 pixels and checks all painting assignments, forward and reverse traversal, jumps, sample taps and swipes at 390 × 844. The control has an additional independent fixture in expected.json. Report any unavailable checks. Real iPhone Safari review stays with Tom.

### Blind trial after review

1. The designer records the same full commit ID for both services. Each uses a separate clean checkout at that revision and records its own result before seeing the other result. Use the revision as the kit version in the report. Embedding a changing commit ID in HTML would invalidate the published control.
2. With the same setup and a fresh temporary directory, use the commands below. No hand edits, regenerated artwork, discretionary sizing, title changes or copying another build.
3. Keep each output private until both are complete. Report commit, Python and browser versions, byte count, SHA-256 and check results. Compare the two digests and, when both files are available, use cmp. Compare visual results under matched viewport, browser and fonts. Identical HTML can wrap differently on different devices.
4. If results differ, preserve both outputs and compare the first difference, input revision and environment before changing code. If a shared layout issue remains, the designer approves a versioned correction and both repeat from a new revision. Only Tom authorizes a public release.

```sh
python3 -B illustrated-readings/kit/build.py the-victory "$out/trial.html"
python3 -B illustrated-readings/kit/check.py the-victory "$out/trial.html"
```

## What controls the result

- Each reading directory contains presentation.xml, boundaries.json and sizes.json. The XML determines the page title, attribution, sections, slide IDs, wording and emphasis. Boundaries must exactly match the one-based section starts. Size overrides are heading sizes in container width units keyed by slide number. An empty object uses the default typography.
- [build.py](kit/build.py) combines these inputs with [header.html](kit/header.html), [display.py](kit/display.py), [reader.js](kit/reader.js) and the 16 optimized [WebPs](kit/theme/). The committed images are authoritative for builds. The inventory describes the original PNG collection. The original masters are unnecessary here.
- The display step capitalizes slide openings, hides edge omissions, uses a plain internal ellipsis and suppresses the bracketed Revised Version attribution. The browser promotes single-line support to continuous headline text when it fits. The XML retains the source conventions.
- Each section advances one family, cycling A through E. For N slides use max(1, round(N / 4.5)) paintings. Distribute the slides evenly with extras first. Each family resumes at its next painting and wraps independently. A through D have three paintings each and E has four.
- [Editorial guidance](EDITORIAL.md) covers selection. Source transcriptions and notes document decisions. The builder consumes the approved XML directly.

## Continuity

Tom chooses material and authorizes releases. The designer maintains this status, settles presentation questions and reviews changes. Editors prepare source folders. Production runs the kit and reports failures. The same person or AI can take different roles in different sessions. Leave unassigned work alone.

At a handoff record the reading, decision, paths, verified revision and next action. For an interrupted edit, save selected ranges, rationale and unresolved questions in that reading’s editorial notes. Use a short numbered exchange only when discussion is needed. Keep conversations and private notes outside the public repository. After a decision, update the relevant source or guide once. The next chat should need only this link and its assignment.
