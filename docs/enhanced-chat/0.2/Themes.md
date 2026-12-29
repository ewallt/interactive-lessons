# Reference themes · EC 0.2

Use with [Core](Core.md) when styling a view. SHOULD start with 1d Navy & Gold and offer 2l Green where practical. A requested theme takes precedence. Support for a switch is recommended. If offered, label the selected option and preserve the active view, playback and navigation. A platform with fixed styling may use accessible native equivalents.

Use the page roles outside cards. Use card roles inside cards and on ordinary buttons, with control-border for button edges. Apply accent to takeaways and numbers. Use inset roles for equations and grouped backgrounds, panel-border around groups, and selected roles for primary or active controls. Match each mathematical symbol to its actual background, including subscripts.

| Role | 1d · Navy & Gold | 2l · Green |
|---|---|---|
| page-bg | #142745 | #0B625B |
| outline | #142745 | #063D39 |
| page-text | #F7F4ED | #F4EFE3 |
| page-text-2 | #C9D5E5 | #F4EFE3 |
| page-title | #FFFFFF | #FFFFFF |
| page-accent | #F0CD79 | #FFE9A8 |
| page-connector | #8CDDD3 | #CDEBE6 |
| card-bg | #263E5C | #FFFFFF |
| card-text | #F7F4ED | #121E2E |
| card-text-2 | #C9D5E5 | #34455A |
| card-title | #FFFFFF | #0F1B2D |
| card-accent | #F0CD79 | #0B625B |
| card-border | #536A84 | #6B6553 |
| control-border | #8296AE | #6B6553 |
| inset-bg | #0C192D | #0B625B |
| inset-text | #F7F4ED | #FFFFFF |
| inset-border | #0C192D | #063D39 |
| panel-border | #0C192D | #FFFFFF |
| selected-bg | #F0CD79 | #0F1B2D |
| selected-text | #0C192D | #FFFFFF |
| selected-border | #F0CD79 | #FFFFFF |
| disabled-bg | transparent over #142745 | #B9D0CC |
| disabled-text | #C9D5E5 | #34455A |
| disabled-border | #8296AE | #34455A |
| edge-on-page | #8296AE | #FFFFFF |
| edge-on-card | #8296AE | #34455A |

## Edges and unavailable actions

Use dashed disabled borders at full opacity. For Navy controls on a card, explicitly fill the disabled background with page-bg. Under Green, card-border and control-border (#6B6553) are for white surfaces only. Surround a white card or button on green with a white outer edge and its dark inner border. Use panel-border against the green page. When the surround changes, choose edge-on-page against page-bg or edge-on-card against card-bg as the outer stroke. Retain the state-specific inner stroke against the fill. A selected Navy button uses its gold fill as the boundary against navy. Never rely on a low-contrast inner stroke alone.

For Green the dark inner border against white measures 5.81:1. Against green it would measure only 1.24:1. The white outer edge against green measures 7.21:1. Check the adjacent surface on each side of a two-stroke boundary.

The role values define the reference palettes. Other themes MAY supply their own values. Retain the same content hierarchy. Prefer a gold accent on navy, generous line spacing, cream body text and serif headings in the default presentation.

Verify Core contrast on actual rendered text, including counters, math, menus and selected states. For the light theme, use at least 3:1 contrast for card, panel and control borders against their surroundings. Dark card edges may be subtle. Check host light and dark appearances, focus visibility and enlarged text. Where a host overrides a color, correct the affected combination before claiming a verified theme.
