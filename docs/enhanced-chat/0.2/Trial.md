# EC 0.2 · Shared trial

Use this lesson unchanged when comparing implementations. Load [Core](Core.md), the pattern under test and [Themes](Themes.md). Send the lesson and its mapping to the presenter. Keep the checklist with the reviewer for an unaided trial. Repeat with the same lesson for each format. No external source is required.

## Lesson · Distance from zero

**1 · Left of zero**

- Takeaway — A negative input can have a positive distance.
- Explanation — Start at zero and move three steps left.
- Equation — `|−3| = 3`
- Note — “Count the steps, whichever way you walk.” (Field notebook, entry 6)

**2 · Right of zero**

- Takeaway — A positive input can have the same distance.
- Explanation — Start at zero and move three steps right.
- Equation — `|3| = 3`

**3 · Equal distances**

- Takeaway — Different inputs can give the same output.
- Explanation — Starting at zero, either walk ends three steps away. Knowing only the distance does not tell you which way the walker went or which of the two marked points the walker reached.
- Equation — `|−3| = |3|`
- Note — The inputs here are real numbers.

## Approved mapping for this lesson

- No separate objective. The three numbered titles identify the units. The quoted notebook entry is original trial text with a fictional attribution. Keep the attribution attached. Backticks delimit expressions and are not content.
- 12A uses the title as point, then takeaway, explanation and display equation as three separate comments. Attach each note to its equation without adding a reveal. Keep quotation and comment distinct.
- 4 uses “Measure each walk” for units 1–2 and “Compare the results” starting at unit 3.
- 8 uses the lesson title centrally and units 1, 2 and 3 as selectable nodes. Exactly two directed links, 1 → 3 and 2 → 3, both labeled “example of”. No additional lines or lenses.
- 12 compares the three worked statements in order by takeaway, explanation, equation and note. Those field names are the IDs and labels. Start with takeaway. Unit 2 has no note.

## Numbered checklist

1. **All views.** Compare three titles, three takeaways, three explanations, three equations and two notes with the original. Verify the literal bars and minus signs, quotation and attribution. Test 320 px, 360 px, desktop, enlarged text and both themes. Inspect disabled and selected states inside the actual host.
2. **12A.** Expect 12 reveals with points at 1, 5 and 9. Pause midway, hide, return and resume. Step back from 5 to 4 and forward again. Resize at 11 and compare the regrouped comments with their measured heights. At 12 wait, replay and check that only one clock advances. With its equation displayed on one line, under reference timing reveal 8 lasts 3,950 ms before 9 (2,300 + 700 + 950). Try reduced motion.
3. **7.** Switch from 12A. Open 3, Reveal next, close 1, Reveal next. Expect 1 and 3 open. Open 2, verify Reveal next is disabled, then Reset. No timer.
4. **3.** Jump to 3, check Next disabled, return to 1 and compare control positions after typesetting.
5. **4.** Count two rows then one. Check the bridge title “Equal distances”. Expand all, close 3 and check 2 of 3 open.
6. **5.** Check the connectors carry takeaways 2 and 3. Opening 1 reveals takeaway 1. Expand and collapse all.
7. **6.** Reveal one field on 1. Reveal all on 2 (three fields), then return to 1 (one of four shown).
8. **8.** Start on 1 with populated details. Check both links end at 3. Select 3 and read its note.
9. **9.** Jump to 3, go Back to 2, Restart at 1. Check disabled controls and progress.
10. **10.** Read every field in normal page flow without expanding anything.
11. **11.** Scroll to the last note and back. Verify stationary header and footer, and outer scrolling at both boundaries.
12. **12.** Select Note. Check “Not specified in source” for 2 and the two attached notes elsewhere. Change theme and Reset.
13. **Teaching variation.** In a separate run release only unit 1 and ask “How far did you walk?” Wait for a reply before releasing 2 and 3. Inspect controls, counts, data and fallback for premature disclosure. Do not count material in the original user request as generated output.
14. **Failure variation.** Remove interaction support. Check that the fallback remains readable, honors the same release limit and reports the missing capability.

For each applicable check record the edition, implementation, host/device, test number, observed result and evidence. Use Passed, Failed, Unsupported or Untested. Record deviations from recommendations separately. A static review does not establish a runtime pass.
