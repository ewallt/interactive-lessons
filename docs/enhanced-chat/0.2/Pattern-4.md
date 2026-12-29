# 4 · Two-Phase Split · EC 0.2

Requires [Core](Core.md). Use only with an explicit division naming the first unit of phase two and supplying both phase labels. Require two nonempty consecutive groups after excluding the optional objective. Never guess the split.

MUST show the objective once in a centered goal card, with its title, takeaway, equation and a Goal details toggle for any remaining fields. Stack two labeled, numbered panels. Place a downward bridge between them labeled with the first phase-two unit's title if supplied. Each closed row shows its source number, title, inline-sized equation below the title aligned right if present, and expansion state.

## Behavior · MUST

| Event | Visible result |
|---|---|
| Open | Goal details and all rows closed. Count only non-objective rows across both panels. |
| Goal details | Toggle the remaining objective fields independently of the rows. |
| Activate a row | Toggle only its remaining fields and update n of N open. |
| Expand all | Open all released rows, leaving the goal unchanged. Switch to Collapse all. |
| Collapse all | Close all rows. Whenever any row is closed the action reads Expand all. |

## Check

Verify the boundary row appears once and its title matches the bridge. Toggle the last row, expand all, then close the first. Verify the goal state and count independently. Test without an objective.

## Fallback

Ask for missing division or labels, or show an undivided ordered view. If the second phase is withheld, omit its bridge and label. Without interaction, show complete permitted sections with any authorized division intact.
