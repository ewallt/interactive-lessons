# 5 · Equation Chain · EC 0.2

Requires [Core](Core.md). Use when most units contain equations. MUST stack one box per unit in source order, with number, title, expansion indicator and display equation. For a unit missing an equation use its title inside the box. Between adjacent boxes draw a short vertical connector captioned with the **lower** unit's takeaway, if present. The first takeaway belongs inside the first expanded box. No incoming connector at the top or trailing one at the bottom.

## Behavior · MUST

| Event | Visible result |
|---|---|
| Open | All boxes closed. Show equations, labels, connectors, Expand all and 0 of N open. |
| Activate a box | Toggle only that box. Show all remaining fields when open, without repeating the connector caption. |
| Expand all | Open every released box. Show N of N open and Collapse all. |
| Collapse all | Close every box. Any partially open set uses Expand all and its actual count. |

## Check

Use three units with distinct takeaways and no middle equation. Check the two captions against units two and three. Open the first box, expand all, close just the last and verify the label and count.

## Fallback

If equations are sparse offer an ordered exposition. Without interaction, print the full chain and details with the same caption placement.
