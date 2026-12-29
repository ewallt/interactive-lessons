# 3 · Slide Deck · EC 0.2

Requires [Core](Core.md). Use for one full unit at a time. MUST show the source step label, title and all available fields on one slide. Place dots below it, followed by Back, a position counter and Next. Reserve the tallest released slide's height as a common minimum to hold navigation steady. Recalculate after fonts, mathematics or layout changes. Never crop a taller slide.

## Behavior · MUST

| Event | Visible result |
|---|---|
| Open | First slide active. Back disabled. |
| Next | Move one slide forward. Disabled at the last. |
| Back | Move one slide backward. Disabled at the first. |
| Select a dot | Show that slide. Synchronize selected dot, counter and boundaries. |

## Check

Compare control positions on the shortest and tallest slides after math loads. Visit every slide by dot and by successive Next actions. With one slide both movement controls are disabled.

## Fallback

Provide the slides as numbered sections with all fields visible. Identify the loss of slide navigation.
