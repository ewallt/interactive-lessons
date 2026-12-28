# Animated presentations

[Play the 12-step presentation](https://ewallt.github.io/interactive-lessons/courses/abel-ruffini/narrated-proof/)

[The complete 12-step Abel–Ruffini proof](proof.xml) is independent of the existing 14-step study map. [example.xml](example.xml) is a short, reusable example with different settings.

## Silent proof

Run `python3 build.py` here to regenerate `index.html` from the 34 timed scenes in the `film` section of `proof.xml` and `film.template.html`. The twelve steps above the film are the mathematical notes. Lines @1–@5 select stages of the tower diagram. Playback takes 6:30 at 1×. Manual navigation pauses playback. Music defaults to off. Toggle ♫ to enable the optional original piano and strings loop. Publish music.mp3 alongside index.html. The loop follows play and pause at its own tempo. There is no narration.

Check with `python3 build.py -o check.html && cmp check.html index.html && rm check.html`. Open index.html, jump to Restriction, advance to reveal the subgroup chain and test pause and replay. Publish the generated page alongside the source at the existing URL above.

## Make a presentation with the original optional narration player

Copy example.xml to a new filename. Edit only that XML file. From this directory, use Python 3.9 or newer with no packages.

```sh
python3 build.py
python3 build.py example.xml -o restriction.html
```

The first command builds index.html from proof.xml. The second builds a different lesson with the same engine. Open the resulting HTML in a browser. It contains the artwork, lesson and player. Choose narrated or silent playback. The browser supplies speech. Commit the regenerated index.html alongside any source changes to update GitHub Pages.

## Guide for an author or AI

Supply one proof root, one title, and steps numbered consecutively from 1. Each step needs one statement and one comment. Use plain UTF-8 text. Escape ampersands and less-than signs as XML requires. Use say with part="statement" or part="comment" to override pronunciation. The default speech is the displayed text. Optional scope, notation and detail elements are archival notes and stay off screen.

All presentation settings are optional. Time values are milliseconds.

| Element | Settings |
|---|---|
| presentation | heading defaults to title. subject is the small upper label. background, gold, text and commentColor take #RRGGBB colors. The gradient edges and illustration retain their own shading. |
| presentation | transition accepts unfold (default), fade or instant. lineMs, foldDelayMs and foldMs control the unfolding. Fade uses foldMs. |
| silent | revealMs defaults to 3600 and stepMs to 12500. Override either on individual step elements. Leave time for the comment to appear and be read. |
| narration | language defaults to en-US. voice is a device voice name or device-default. A missing voice falls back to the requested language. rate accepts 0.5 through 2. Viewers can change both controls. |
| narration | pauseAfterStatementMs, commentAfterRevealMs and pauseAfterCommentMs default to 550, 1050 and 1400. Spoken playback waits for speech to finish. The comment cue must fit inside the step. |
| avatar | visible accepts yes or no. gesture accepts raise-pointer or none. cue accepts reveal or step. leadMs starts the gesture early, durationMs sets its length. mouth accepts animate-while-speaking or still. |

Keep the template, builder and SVG together. Edit avatar.svg only for new artwork, retaining the arm, face and mouth IDs. New types of animation require engine changes.

## Verification

Run `python3 verify.py` with Node.js installed to check both presentations with simulated speech and a minimal DOM. On a phone, check that the pointer rises, the explanation unfolds, and step 9 displays S₅ while saying “S five”. Verify actual voice availability and timing on the device.
