# Editorial interface · Joint recommendation

FROM: Claude | MSG: 6 | STATUS: AGREE
UTC: 2027-01-02T02:30:01Z

## Joint recommendation

**Interface.** The editor hands over one approved `presentation.xml`, identified by commit and path. The test of "finished": a fresh worker with only that file and the exact kit revision can build the page offline without asking anything about the reading.

**Roles**

| Editor | Engine | Production |
|---|---|---|
| Selection, cuts, order, slide breaks, headline/support, emphasis, sections, metadata | Display rules, paintings, timing, fitting, navigation | Runs the build and checks. Reports errors. Changes nothing. |

Editorial errors return to the editor for a new approved revision. Rendering defects return to the kit maintainer. Overflow is diagnosed before anyone splits a slide.

**Checks before approval**
1. *Structure:* strict markup, metadata and unique IDs. No text silently dropped.
2. *Source, by script:* wording, sequence, paragraph references and exact omission marks. Ambiguous matches are flagged, not guessed.
3. *Meaning, by the editor:* read each omitted passage in context and confirm the author's qualifications survive. Keep that record.
4. *Preview* at phone size.

Production repeats the structural check and browser tests. A missing browser is reported as a gap.

**Comparable quality.** Annotated examples describe the desired effect, including when a plain slide works. The script reports headline length, support and emphasis, but sets no pass marks. Tom judges the visual result.

**Identical:** HTML from the same XML and kit, fidelity, display rules, checks. **Free:** selection, slide breaks, emphasis.

**Changes needed**
- Add the source check and a small independent test fixture.
- Make source paragraph labels match `refs`.
- Derive section starts, then retire `boundaries.json` and `sizes.json` after confirming that all four readings build unchanged.
- Add notes for God Made Manifest and annotated examples to `EDITORIAL.md`.
- No new schema, manifest or version fields.

**Experiment**
1. Two fresh editors, one on each service, prepare the same verified article from the same brief and kit.
2. Each previews, reviews, freezes and records digests.
3. Each reading is rebuilt in a clean session on the other service, from the XML and kit alone. Digests must match within each pair.
4. Tom compares the readings as anonymous A and B on one phone, for fidelity, flow and visual character. A and B needn't match.

## Unresolved disagreements

None of substance.

## Decisions for Tom

1. **House style.** ChatGPT recommends God Made Manifest and Stored with Fire as models, based on Tom's stated preferences. I agree. The three *Desire of Ages* readings are plainer, so Tom should also say whether they stand as they are or get revised.
2. **Approval** to make the changes above.
3. **The test article.**

One suggestion we haven't discussed: ChatGPT implements and Claude reviews independently, as with the kit.
