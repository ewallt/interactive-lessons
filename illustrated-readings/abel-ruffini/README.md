# Abel–Ruffini
[Open the illustrated proof](https://ewallt.github.io/interactive-lessons/illustrated-readings/abel-ruffini/)

From this directory run `python3 build.py` to write the self-contained `index.html`. The slide text comes from Abel-Ruffini.xml. Section titles come from the second-level headings in Abel-Ruffini.md. Keep the two in sync. The reader template is layout and the fixed background is study.png.

To exercise navigation using Node, run `npm install --no-save --package-lock=false jsdom@26` then `node test.cjs`. Check visual layout and touch gestures separately on a phone.
