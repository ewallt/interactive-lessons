# 11 · Vertical Scroller · EC 0.2

Requires [Core](Core.md). Use when a long exposition must occupy constant space. MUST keep the subject and a short footer hint (“Scroll inside the panel”) fixed around an independently scrolling stack of complete cards. Show an objective once at the top if supplied, then each unit's title and fields. No added summary, step controls, collapsing or horizontal swiping. SHOULD allow about 460 px for the scrolling area, less on short screens.

## Behavior · MUST

| Event | Visible result |
|---|---|
| Open | Start at the top with the first card visible. |
| Touch, wheel or keyboard within the panel | Move only the cards while there is room in that direction. Keep panel height, header and footer fixed. |
| Reach top or bottom | Allow further outward scrolling to pass to the surrounding page. If everything fits, never trap scrolling. |
| Viewport changes | Adapt height if needed and preserve the reading location. |

## Check

Reach the last field and return to the first by touch and keyboard. Confirm the outside page moves at both limits. Repeat with short content and enlarged text.

## Fallback

If independent scrolling fails, disclose it and offer [Styled Response](Pattern-10.md) with all cards in normal page flow.
