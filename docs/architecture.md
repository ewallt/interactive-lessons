# Architecture

The catalog links to independent lesson directories. A static server supplies ES modules and JSON. The first example lives in [Galois theory](../subjects/mathematics/galois/lessons/conjugating-a-rotation/).

## A single move

1. The controller receives a click and changes the guided cursor or exploration history.
2. The lesson model reduces the ordered operations using the cubic model. Each snapshot includes the incoming state and the resulting state.
3. The view reads that snapshot for both the table and the diagram. Playback interpolates the diagram between endpoints. Replay reads the same snapshot again.

## Boundaries

- framework/navigation controls time and cancellation. It knows nothing about roots.
- components supply coordinates, marker placement and table rows. Their neighboring specs define contracts.
- subjects owns the domain, conventions, lesson content and lesson-specific adapters. Study and Explore have independent session state.
- A future course manifest will reference lesson paths in order. Embed independently scoped instances when multiple lessons share a page. The current controller expects one document per lesson.
- A future OBS view will consume the same snapshots. See [presentation mode](standards/presentation-mode.md).

## Current lesson data contract

lesson.json is an ordered array. Each entry has title, description, equation, next and label strings. action is null (initial state), c, s1 or s2. reset is a boolean applied before the action. label describes the cumulative map in guided mode. Explore labels the latest move. These operation names and the three-factor formula belong to this lesson.

See decisions [001](decisions/001-mvc.md), [002](decisions/002-composability.md) and [003](decisions/003-object-identity.md).
