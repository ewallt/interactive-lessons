# 7 · Interactive Accordion · EC 0.2

Requires [Core](Core.md). Use for independent access to topics in any order. A lesson needs at least one permitted unit. For no available units, show a brief status without controls.

## Map the source

MUST present one card per permitted unit in source order. Label it with the title, otherwise the point, otherwise a neutral unit number. Include a supplied takeaway in the header when permitted. SHOULD underline it. Display open or closed state explicitly. Allow long headers to wrap.

On expansion show all remaining fields in source order. A point used as the header need not be repeated. When a separate title exists, keep the point in the body. Keep comments distinct and ordered, with quotations and notes visibly associated. Nest only real source subdivisions. A header-only unit may show a neutral “No additional detail” on expansion.

## Behavior · MUST

Start with every card collapsed and every header accessible. There is no timer. Keep the lesson title and a count of open cards available.

| Action | Result |
|---|---|
| Activate a header | Toggle just that card. Leave other cards unchanged. |
| Reveal next | Open the earliest currently closed card in source order, even if previously opened and closed. Keep other cards open. |
| All open | Disable Reveal next until a card closes. |
| Reset | Close all cards. Disable Reset when none are open. |
| Any change | Show the current count as n of N open. A theme change preserves the open set. |

Equivalent accessible controls MAY use different labels. A requested single-open variant must be identified as a variation.

## Check

With three cards, open the third, then Reveal next. Cards one and three should be open, count 2 of 3. Close one and Reveal next again. One reopens. Open two, check the all-open state, then Reset. Verify the longest detail remains reachable and headers do not disclose withheld material.

## Fallback

If independent expansion is unavailable, give the permitted sections in order with visible headings and details. Disclose that expansion is unavailable.
