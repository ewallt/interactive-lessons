# Avatar Panels

[Play Galois](https://ewallt.github.io/interactive-lessons/tools/avatar-panels/poc/?lesson=galois-01) · [Play God Is Not a Criminal](https://ewallt.github.io/interactive-lessons/tools/avatar-panels/poc/?lesson=god-is-not-a-criminal) · [Lesson files](poc/lessons/) · [Shared player](poc/index.html)

## Create a presentation

Add one UTF-8 XML file to `tools/avatar-panels/poc/lessons/`. Use a short lowercase slug with digits and hyphens (1–80 characters, starting with a letter or digit). For example, save this as `one-equation.xml`.

```xml
<lesson title="GALOIS THEORY">
  <scene>
    <point>What follows from x³ = 2?</point>
    <comment>Multiply both sides by x.</comment>
    <comment>x⁴ = 2x</comment>
  </scene>
</lesson>
```

No registration, player edit or video rendering is needed. Once GitHub Pages deploys, append `?lesson=one-equation` to https://ewallt.github.io/interactive-lessons/tools/avatar-panels/poc/. Omit the extension. The original URL defaults to galois-01. Only publish content intended for public access.

## Writing

Use a brief header, one or more scenes, one short point per scene and one or more comments in order. Each comment is a single reveal. Keep text on one line in the XML and use | inside a comment for an intentional line break. Use Unicode math and escape &amp; and &lt; as `&amp;` and `&lt;` in XML.

The player measures wrapped lines. A comment uses one panel per three lines, up to nine lines total. If it needs more space than remains, previous comments clear and the point stays. Split comments longer than nine lines. Aim for one to three comments per point. Leave layout and timing to the player.

## Check

Open the published lesson and check the first point, a long comment, Next, Back and Replay. Expect one step per point and comment. The gear switches Classic, Whiteboard and System without restarting. A URL can specify `&theme=whiteboard`, `&theme=classic` or `&theme=system`. Otherwise the browser uses its saved choice, initially Classic.
