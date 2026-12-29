# 12 · Interactive Comparative Matrix · EC 0.2

Requires [Core](Core.md). Use for at least two comparable entities with shared attributes. Require source-backed attribute IDs, labels and order, or an explicit mapping of existing fields to dimensions. A mapping MAY specify the default. Never infer values or write summaries to fill gaps.

MUST show a labeled dimension selector and two columns for entity title and selected value, one dimension at a time. Preserve entity order. Keep qualifications with values. Wrap or stack each pair on narrow screens. Retain objectives, relationships, notes, references and nonshared fields via clearly labeled source details. Distinguish absent values (“Not specified in source”) from zero, a negative or explicitly inapplicable value. Withheld data must never appear as missing data.

## Behavior · MUST

| Event | Visible result |
|---|---|
| Open | Select the approved default or first comparable dimension. Populate every row immediately. |
| Choose any dimension | Update the label and all values together without reordering entities. First and last options are directly selectable. |
| Toggle source details | Open or close only the requested detail. Preserve selection. |
| Change theme | Preserve dimension and open details. |
| Reset or change subject | Restore the applicable initial dimension and close details. Discard stale mappings on subject change. |
| Optional discussion | MAY start a separate conversation about the selected dimension. Keep new analysis outside the source. |

## Check

Compare every cell with the corresponding unit. Check an absent value beside an explicit negative, change dimensions with details open, switch theme, then reset. Confirm long values and nonshared notes remain reachable.

## Fallback

If the mapping is insufficient, ask for it or offer a unit-based view. If only interaction is missing, present each supplied dimension in turn with complete details and disclose the limitation.
