# 6 · Layered Reveal · EC 0.2

Requires [Core](Core.md). Use for self-paced recall within each unit. MUST show dots, Back, position, Next, then step number and title. Place reveal controls and “k of m shown” above the growing card. Each present field is one layer in Core's standard field order, followed by additional fields in their own order. Respect source dependencies. Title and number are persistent navigation.

## Behavior · MUST

| Event | Visible result |
|---|---|
| Open | First unit, zero layers shown in every unit. Hide the empty card. |
| Reveal next | Append exactly one layer. Disable when k = m. |
| Reveal all | Show all m permitted layers of this unit. Change to Hide all. |
| Hide all | Return this unit to zero, hide its card and restore Reveal all. |
| Back / Next | Move one unit, disabling Back at the first and Next at the last. Restore the destination’s layer count. |
| Dot | Jump directly and restore the same per-unit state. |
| No layers | Keep the heading and 0 of 0. Disable both reveal controls. |

## Check

Reveal one layer on the first unit, reveal all on another and jump back. Confirm the first retains exactly one. Hide all and verify no other unit changed. Test a missing intermediate field.

## Fallback

Provide the released fields under each heading in layer order. Explain that progressive disclosure is unavailable.
