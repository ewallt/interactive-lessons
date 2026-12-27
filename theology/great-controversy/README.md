# Behold Your God

[Play the 14-section overview](https://ewallt.github.io/interactive-lessons/theology/great-controversy/) · [Annotated narrative](storyline.md) · [Framework](framework.md) · [Two-scene preview](preview/)

## Playback decision

Use silent, timed playback by default for this series. Keep the animated lecturer, point and commentary reveals, references, section menu, pause, navigation and replay. The public player starts automatically and hides speech controls. Device voices still require pronunciation and pacing adjustments. Revisit narration when built-in voices consistently read the material well with little manual correction.

## Rebuild

The root element in presentation.xml sets `playback="silent"`. Omitting the attribute also selects silent mode. To restore the narrated and silent playback choices, change it to `playback="choice"` and rebuild. Keep the voice preferences and pronunciation overrides in either mode.

Edit [presentation.xml](presentation.xml) and run `python3 build.py` here. Commit the regenerated index.html and storyline.md. The local template extends the preview independently of the mathematics player. References are displayed and omitted from speech. Use the section menu before or during playback. 

## Optional narration

Points prefer Daniel and commentary prefers Moira. Commentary falls back to the point voice, and the point falls back to the device default. Select voices independently. Edit pronunciations/word in XML for recurring speech substitutions or add a say element with part="point" or part="comment" inside a scene for an individual override. Displayed text stays unchanged. The study references are draft leads for editorial review.
