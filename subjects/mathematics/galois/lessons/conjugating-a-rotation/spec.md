# Conjugating a rotation · reference lesson

## Objective
Show that cs₁c⁻¹ = s₂ by comparing the images of all three roots of t³ − 2. Assume complex conjugation, roots of unity and right-to-left composition. Use the [Galois conventions](../../conventions.md).

## Model and visual
Use one column per original input. Store its image as an exponent j in ωʲx modulo 3. A reflection sends j to −j and a rotation adds k. Hence conjugating s₁ sends j to −(−j+1) = j−1. The roots generate the splitting field, so agreement on all roots determines the automorphism.

Place x on the positive real axis and ωx above ω²x on the left. Fixed white text names the values. Markers 1 white, 2 yellow and 3 red move. Follow 1 in the written explanation. Reflection exchanges the two left positions along separated illustrative paths.

## Independent acceptance key

| Cumulative map | White 1 | Yellow 2 | Red 3 | Cue |
|---|---|---|---|---|
| e | x | ωx | ω²x | Identify inputs |
| c⁻¹ | x | ω²x | ωx | Swap 2 and 3 |
| s₁c⁻¹ | ωx | x | ω²x | Turn 120° counterclockwise |
| cs₁c⁻¹ | ω²x | x | ωx | Swap 1 and 3 |
| s₂ from e | ω²x | x | ωx | Turn 120° clockwise |

## Behavior
Start at identity. Advance one row per tap. Highlight the current factor, keep previous rows, and compare the last two. The final comparison restarts the diagram from identity. Replay repeats one transition. Back restores the preceding row. Explore starts separately at identity and appends c, s₁ or s₂ in tap order, with undo and reset. Returning restores the guided cursor.

Use the complex-plane, numbered-marker and permutation-table modules with shared playback. Reduced motion shows endpoints immediately. A later OBS view should preserve cue order, labels and colors. Verify against every row above and the interaction checks in docs/workflows/validation.md.
