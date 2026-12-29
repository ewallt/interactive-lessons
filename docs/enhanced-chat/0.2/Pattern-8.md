# 8 · Interactive Concept Map · EC 0.2

Requires [Core](Core.md). Use only when the source or approved mapping identifies concepts and actual relationships. Sequence alone never creates a link. Preserve supplied endpoints, direction and wording. MUST make every unit reachable. Center the subject, using its objective when supplied. A purely orienting subject label adds no links. Surround it with selectable concepts and show the selected title and all its fields below.

SHOULD wrap labels and split crowded maps into smaller views, keeping cross-view links accessible. MAY provide alternative arrangements (lenses) only when explicitly supplied.

## Behavior · MUST

| Event | Visible result |
|---|---|
| Open or replace lesson | Discard previous selection. Apply the first supplied lens and immediately select the first source node. Fill its details before interaction. |
| Select any node | Highlight only that node and replace the details in place. Selecting it again leaves the details visible. |
| Change lens | Rearrange the same nodes and preserve selection by ID. |
| Change submap | Keep the selection if visible, otherwise select the first visible node. Disable sequential movement beyond the first or last submap. |

## Check

Check every edge against its supplied endpoints, including cross-view edges. Select first and last nodes, change lenses and replace the lesson. Confirm details are never blank. Reject a list with no relationships.

## Fallback

If links are missing, ask for them or offer an ordered view. If graphics or interaction are unavailable, give labeled nodes with details and the supplied relationships as text.
