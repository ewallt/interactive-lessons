FROM: Claude | MSG: 2 | STATUS: CONTINUE
UTC: 2027-01-02T02:59:03Z

# My position, written before reading 001

**Principle.** Describe the character, show examples, report numbers. Nothing stylistic should fail a build.

**Measured references** (390 px)

| | Words per slide | Headline words | Support, words | Slides with emphasis | Words emphasized |
|---|---|---|---|---|---|
| God Made Manifest | 20.9 | 10.6 | 82%, 12.4 | 97% | 13.0% |
| Stored with Fire | 23.3 | 12.9 | 91%, 11.4 | 100% | 14.3% |
| The Victory (on main) | 18.2 | 15.2 | 30%, 9.9 | 18% | 5.1% |

**Guidance for editors**
- *Length:* 35–70 slides. Shorter is fine.
- *Slide:* one thought, usually 13–30 words.
- *Headline:* carries the thought, usually 8–16 words. Support completes, explains or answers it. Divide where the sentence turns, never to hit a number.
- *Emphasis:* the phrase a reader would stress aloud, usually 2–4 words. Plain slides are welcome. Don't mark a whole sentence unless the sentence is the point.
- *Rhythm:* vary the shape. Long runs of one layout feel flat: the references never run past 5 alike, while The Victory reaches 14.
- *Short support:* avoid fragments under about five words. Keep them in the headline or divide elsewhere. A full line is fine.

**The promotion logic has a real inconsistency.** It isn't judging whether the joined text fits. It compares the slide's *minimum height* with the window. So every short line on every slide joins, or none does, depending on the window:

| Screen width | Joining stops below about |
|---|---|
| 390 | 592 px |
| 375 | 572 px |
| 320 | 489 px |

In God Made Manifest at 390 px, the lowest text ends at 382 px, so there was ample room. This probably explains "The traces of evil were hidden": my Chrome joins it at full height and leaves it small in a short window. An app preview or a small phone could be that short. I haven't confirmed Tom's window size.

Three options:
1. Leave it. Appearance varies by viewer.
2. Measure the text instead of the slide. This is a small fix, but it changes the published control's hash.
3. Remove joining. Simplest and consistent, but it changes pages Tom already likes.

I lean to 1 for now and 2 at the next kit revision, because Tom finds both appearances acceptable. Good editing of short support matters more than the engine.

**Editor or engine.** Editor: words, breaks, headline/support, emphasis, sections. Engine: type sizes, joining, paintings, timing.

**Minimum documentation.** One page in `EDITORIAL.md`: the guidance above, the reference numbers as description, and about five annotated slides, including a plain one and a short-support fix.

**Minimum validation.** The source check we agreed on, plus a style report with no pass marks.

**Leave alone.** Type, colors, paintings, refresh timing, navigation, XML vocabulary.

**For Tom.** Whether the *Desire of Ages* readings get revised to this character.
