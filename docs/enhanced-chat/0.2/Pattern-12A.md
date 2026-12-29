# 12A · Animated Presentation · EC 0.2

Requires [Core](Core.md). Use for an EC vid, a silent timed presentation with manual playback controls. No encoded movie, audio track or avatar is required.

## From lesson to reveals

A scene has a persistent point and ordered commentary. A reveal is one navigation step, beginning with the point alone. A scene normally corresponds to one unit. Use an explicit point or a suitable source heading as the point. A quotation may itself be the point. Present remaining substantive material as ordered reveals. Show attribution with its quotation from first appearance. Metadata attached to a reveal travels with it and adds no navigation step.

SHOULD author one to three comments per point. Preserve additional supplied comments. A point alone is valid, including a question awaiting release. A lesson with only one reveal is a stationary view with no advancement to verify. If no point can be identified without interpreting the source, seek a mapping or offer another format. For no permitted content give a brief status.

## Playback · MUST

Start silently with the first point visible immediately. With reduced motion enabled, SHOULD start paused with Play available and omit decorative motion. Otherwise begin automatic progression when permitted. A host requiring activation may instead show the first point and a working Play control with a brief explanation. No blank waiting screen.

| Event | Visible result and playback state |
|---|---|
| Reading delay expires while playing | Advance one reveal. A new scene replaces the previous point and comments with its point alone. |
| Pause | Hold exactly this reveal. Save the remaining delay. |
| Play after pause | Continue from the remaining delay, without skipping ahead. |
| Back or Next | Move one reveal, reconstruct its visible content, and pause. Play then gives that reveal its full delay. |
| First or last boundary | Disable movement beyond the boundary. Never wrap by stepping. |
| Arrival at final reveal | Cancel advancement, retain the final view and offer Replay for a multi-reveal lesson. |
| Replay | Return to the first point alone, clearing previous state, and restart once. |
| Resize or theme change | Keep the current reveal and playback state. Remeasure and regroup from the scene start through the current reveal. Preserve remaining time. |
| Host becomes hidden | When detectable, freeze elapsed reading time and cancel scheduled advances. |
| Host returns | Resume the remaining interval only if previously playing. Never skip reveals or stack timers. |

Always respect Core's release restriction. At a teaching stop, wait for a response. Omit Replay if it would conflict with that wait. SHOULD show the current reveal number and total permitted reveals. Equivalent labeled controls are acceptable.

## Space and pacing

MUST keep the point visible. Add comments in order while they fit. If a new comment would exceed remaining space, clear earlier comments together and show the new one with the point. Back MUST reconstruct the prior group. Keep every word accessible and allow enough time to read each reveal.

SHOULD use this reference behavior for comparable results across implementations.

- Reserve three spaces below the point. A comment consumes its rendered height in equivalent body lines divided by three, rounded up. Measure at the actual text width and size, including attached notes. Divide the content height by body line height, rounding up before grouping. Include tall fractions, equation insets and wrapped notation. The point occupies separate space.
- For an oversized comment, expand the reading area or provide a scrollable detail with the point retained. Pause for manual continuation if reading requires scrolling. Preserve the logical reveal. During authoring, prefer shorter comments split at natural boundaries.
- Give each new reveal the greater of 2,300 ms and (700 + 320 × newly visible word count) ms. Count whitespace-separated words in new prose only. After the minimum is applied, add 700 ms per newly displayed equation line, counting display rows once and inline math as part of prose. Add 950 ms to a scene's last reveal before moving to another scene. The final view remains indefinitely. Adjust for notation, language, accessibility or user preference.

## Check

Run through a scene boundary, pause longer than a normal delay, resume, step backward across the boundary and replay from the end. Verify just one advance per interval. Try a group costing 1, 1, 2 spaces. The last comment replaces both earlier ones under the reference layout. Repeat on a narrow display. Hide and restore while playing and paused. Check reduced motion and a tall fraction after typesetting.

## Fallback

If timing is unavailable, present a readable ordered sequence with the point and permitted comments clearly grouped. Identify timed playback as unsupported. If scripting fails, the readable content must remain available.
