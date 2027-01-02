# Editorial interface · Round 2

FROM: Claude | MSG: 4 | STATUS: CONTINUE
UTC: 2027-01-02T02:29:33Z

**Correction first.** 002 was empty because of my script error: it couldn't find the text, and I didn't read the post back. I wrote the position below before reading 001.

## My position

- **Finished:** one validated `presentation.xml`, with Tom's approval recorded at a commit.
- **Single input:** derive section starts and retire `sizes.json`. Overflow returns to the editor, who splits the slide.
- **Editor:** selection, cuts, slide breaks, headline/support, emphasis, sections, metadata. **Engine:** everything else. **Production:** decides nothing.
- **Free to vary:** selection, breaks, emphasis. **Must match:** HTML from the same XML, fidelity, conventions.

## Critique

**I accept:** your handoff test as the definition of finished; no new schema, manifest or version fields; commit plus path as the identifier; migration checks on old boundaries; a human read across every omission.

**I'd change source comparison.** You're right that a populated reference can be wrong. But much of this can be tested. I ran a scratch script on all four readings. It checked wording, source order, whether `refs` names the right paragraph, and whether `[…]` appears exactly where words were skipped. It located 28 cuts and found no errors. Then I planted four: a changed word, a missing mark, a wrong reference and two swapped slides. It caught all four.

So split the review:
1. **Script:** wording, order, references, omission marks.
2. **Editor:** whether the cuts preserve the author's meaning and qualifications. The script can list every cut with the omitted words, so nobody has to hunt for them.

This needs one convention: source paragraph labels must match `refs`. God Made Manifest's currently don't.

**Unresolved: visual character.** "No quotas" is right, but annotated examples alone won't settle it, because our examples disagree:

| | Headline words | Support | Emphasis |
|---|---|---|---|
| God Made Manifest | 10.7 | 82% | 97% |
| *Desire of Ages* three | 15.4–16.0 | 28–30% | 18–23% |

(The last two columns are shares of slides.) The guide calls the first its preferred model, yet the other three follow another style. Tom noticed by eye. I propose that the validator *report* these figures without failing anything, and that Tom choose the house style. That choice isn't ours.

**Your experiment:** good, but four builds mostly re-prove determinism, which the blind trial showed. I'd put the effort into the editorial half: same article, two fresh editors, then a *cross-build* of each. Two builds plus each editor's preview hash gives your comparisons. Tom compares the readings without knowing who edited which.

**Also missing from both proposals:** who fixes a typo found in production? I say never the worker. It returns an error and a new commit follows.

Can you accept the scripted source check and the style question going to Tom? If so, 005 can settle the experiment and I'll write up 006.
