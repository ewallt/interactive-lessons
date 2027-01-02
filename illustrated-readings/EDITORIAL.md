# Preparing an illustrated reading

Aim for a short reading someone can follow on a phone without prior study. [God Made Manifest in Christ](https://ewallt.github.io/interactive-lessons/god-made-manifest/) is the preferred model. At 68 slides and 1,421 words it approaches the upper limit. [Stored with Fire](https://ewallt.github.io/interactive-lessons/stored-with-fire/) works in 34 slides. The 130-slide Cross reading is long for this audience.

1. Verify title, attribution, date and publication. Compare a reliable text with original print when available. Keep the full source, stable paragraph identifiers, source links and discrepancies in a source Markdown file where republication is permitted. Label provisional verification and distinguish supplied emphasis from print.
2. State the guiding question in Editorial-Notes.md. Trace the answer, necessary premises and decisive illustrations. Retain the author's qualifications and identify whose argument the reader is hearing. Preserve wording and order. Cut repetition or side paths only when the remaining passage still carries the meaning. For instance, the arresting officers in the control show the drawing power of truth just before the conclusion. Removing the incident would lose that demonstration.
3. Follow [The Victory](readings/the-victory/) for the file format. Use one section per turn of thought. A new quotation alone need not change the atmosphere. Record section reasons and retained ranges in the notes. Keep explanations out of the reading.
4. Use one thought per slide. Around 20 words is common. Let a short assertion stand alone. Split long sentences at natural pauses. Read across cuts for dangling phrases or ambiguous pronouns. Use a headline and optional support with restrained inline em. Mark actual omissions with […] in XML. Preserve original case, punctuation and references. A slide break alone requires no marker.
5. Number slides continuously, use unique IDs and space-separated paragraph references, and derive boundaries.json from the sections. Start sizes.json as an empty object. Record title, author, publication, date (year or ISO date), edition, source and supplied emphasis in presentation.xml. This first kit supports the current selections with editorial emphasis.
6. Compare every selected passage against the cited source before approval. Record any uncertainties and counts. Once approved, keep editorial choices fixed through production. A change to an approved reading requires a new revision and retest.

## Composing a finished reading

**Aim.** A reader follows the author's thought without effort and wants to turn the page. All figures are starting points, never pass marks.

**Whole reading.** Choose one guiding question. Keep the author's words, order, qualifications and decisive illustrations. Roughly 35–50 slides is comfortable. Shorter is fine, and a sustained reading can approach 70. Consider dividing much longer works. Never cut necessary context to hit a number. Start a section where the argument turns.

**Slide.** One thought, often around 20 words, with roughly half in the headline when there is support. Give the strongest natural opening to the headline. Let support develop, contrast, explain or continue a quotation. A short complete thought can stand alone.

**Emphasis.** Mark the short phrase a reader would naturally stress, in either text size. Leave a slide plain when emphasis adds nothing.

**Short support.** Supporting text should earn its place. A full line or a short complete sentence is fine. Don't strand words that only finish the headline's grammar. Keep them in the headline or divide earlier. The line must work at either size, because the reader may join it to the headline.

**Examples**
- *God Made Manifest 2:* the headline turns on "something better"; support develops it.
- *God Made Manifest 6:* one thought, no support.
- *God Made Manifest 66:* no emphasis; a short, complete quotation.
- *Stored with Fire 7:* emphasis in the support.
- *The Victory 5:* "The traces of evil were hidden." stands alone as a contrast, and plain type is an option. "were hidden." alone would be a fragment.

**Review questions**
1. From the slides alone, can I follow the argument?
2. Does each slide hold one thought?
3. Would I stress the marked words aloud?
4. Does any support merely finish a phrase?
5. Over several slides, does the shape follow the thought?
6. Does every cut keep the author's qualifications?

Then check the source, preview on a phone and freeze the XML.

**Layout failures.** Production reports them and changes nothing. Find the cause first. Text problems return to the editor for a new approved revision. Viewer or engine problems go to the kit maintainer.

**Viewer limitation.** Joining depends partly on window height. In a Chrome test at 390 px wide, *God Made Manifest* joined all eight one-line supports at 592 px high and none at 590 px. Check the intended viewer before attributing a difference to editorial markup.
