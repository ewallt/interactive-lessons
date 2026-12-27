# Abel–Ruffini · narrated proof

The source of truth for this 12-step presentation is [proof.xml](proof.xml). It is independent of the 14-step study map. Each statement and comment is displayed. A say element overrides the corresponding spoken text. Details supply the mathematical reasoning for review and are deliberately silent.

Run `python3 build.py` in this directory to generate presentation.html, then open that file in a browser. Python 3.9+ needs no extra packages. The template embeds the SVG lecturer, all text and the speech script. No hosted demo is required. Speech depends on the device. Silent mode uses a fixed reading interval.

The presentation element records the original timing, colors and cues. These settings are implemented in player.template.html. Keep the two in sync when changing the design. Edit avatar.svg to change the lecturer while retaining the arm, face and mouth IDs.

Check that both modes start on step 1, explain each statement and finish on 12. Step 9 should show S₅ and say “S five”. Replay should return to 1. For the simplicity argument the allowable class totals dividing 60 are exactly 1 and 60.
