# Can Avatar Panels run economically inside Enhanced Chat?

Investigation handoff · December 28, 2026

## Start here

The goal is to ask for a short explanation on a phone and watch it unfold in the conversation. Ideally the model writes only a few points and comments. A reusable engine handles everything else. The immediate question is whether the current chat client can deliver that experience at a cost comparable to a simple interactive accordion.

Start with the delivery mechanism. A working player in a separate Preview tab proves playback there. It leaves placement inside the message and the cost of delivering the player unresolved. Investigate those two questions independently before building another engine.

“EC” means Enhanced Chat in these conversations. It is a convenient label for several experiences. Determine how each comparison actually renders before treating them as the same technology.

## Working baseline

- [Live Galois example](https://ewallt.github.io/interactive-lessons/tools/avatar-panels/poc/?lesson=galois-01) · [XML](poc/lessons/galois-01.xml) · 22 steps
- [Live theology example](https://ewallt.github.io/interactive-lessons/tools/avatar-panels/poc/?lesson=god-is-not-a-criminal) · [XML](poc/lessons/god-is-not-a-criminal.xml) · 15 steps
- [Authoring guide](README.md) · [Shared browser player](poc/index.html) · [Separate MP4 workflow](../../docs/workflows/in-chat-video.md)

The browser player loads one XML file by lesson ID. The point stays visible as comments accumulate. Three available rows permit three short reveals, a double-height comment and a short one, or a single long comment. The player measures wrapped text in the chosen font. Each three lines occupy one row. A comment appears as one unit. When it cannot fit in the remaining rows, the player clears earlier comments and keeps the point. A comment over nine lines needs editing.

The reading interval is the greater of 2.3 seconds and 0.7 seconds plus 0.32 seconds per word, with 0.95 seconds extra after the last comment of a scene. The professor sits beside the controls. Back and Next step through reveals. The gear changes themes without losing position. Silent playback is intentional.

The existing GitHub route works well for reusable public lessons. A different workflow produces rendered MP4s for custom illustrations. Preserve both while investigating a third, conversational route.

## What happened on the iPhone

Three self-contained HTML preview responses were tried with a two-point Galois lesson. These were experiments in the conversation. The linked GitHub player is a separate implementation.

| Trial | Implementation | Evidence and limits |
| --- | --- | --- |
| 1 | Embedded XML, DOMParser, JavaScript-generated steps and timers, CSS avatar | Screenshot showed the Code / Preview interface with Preview selected. Header, professor and buttons appeared. Point, comments and step counter were blank. The original progress bar was full by default. No error log was captured. |
| 2 | Literal HTML content, CSS radio selectors and manual Next/Back | User reported that it rendered correctly and lacked automatic playback. This established a usable static baseline. |
| 3 | Literal HTML, timed CSS keyframes, checkbox controls and an animated SVG professor | User reported that it worked. Two points with three comments each played in a 42-second loop. The response included all markup, styles, artwork and timings. Individual controls, persistence and actual placement in the conversation were not independently verified. |

Trial 3 used manually scheduled reveals, fixed comment boxes, two appearances and no automatic text measurement. Replay duplicated keyframes. It did not demonstrate the full XML workflow. No evidence yet establishes that JavaScript is categorically unavailable. Trial 1 could have failed during parsing, initialization, a particular API call or preview processing. The screenshot alone cannot distinguish these causes.

## Investigation order

### 1. Find out who supplies the renderer

Inspect the current session’s supported preview, visualization, accordion and other EC output contracts. Check current official documentation where relevant. Compare a native interactive component, a self-contained HTML preview, a generated HTML file and the existing hosted player. Identify which ones the client can show directly in the conversation, which require a tap into Preview, and which open a separate page. A successful desktop browser test does not establish iPhone chat behavior.

For each route, trace the bytes from model output to the screen. Can a supported component accept only lesson data? Can a tool supply a generated artifact to the same inline renderer without the model printing the artifact again? Can the client reuse a template by identifier? Distinguish a reusable authoring instruction from a reusable runtime. Respect the preview contract and sandbox restrictions. Record unsupported or unknown capabilities explicitly.

### 2. Isolate the first failure cheaply

Use a tiny diagnostic with a visible static label. Add independent indicators for CSS animation, a script changing a label, a button event and a timer. In a second test check whether an embedded XML element survived, whether DOMParser succeeds, and how many scenes it finds. Show failures as text on screen. Test optional APIs such as matchMedia separately. In trial 1, the change listener was registered before the first render, so an exception there could leave every dynamic field blank.

Run only the probes needed to distinguish the remaining possibilities. Keep an initial point visible even if scripting fails. Ask for a short phone observation only where the investigator cannot see the actual client. Capture whether the user had to open a separate viewer and whether the lesson advanced without a tap.

### 3. Compare costs using identical content

Use the same two scenes in all experiments. Include one comment that wraps to four to six lines. Compare manual accordion, automatic CSS presentation, a minimal JavaScript player if supported, and an XML-only addition to the hosted player. Separately test one scene versus six to expose fixed overhead.

Record model-emitted characters or measured tokens, tool calls, time to first usable display, taps, and whether a new public file is required. Keep generated file size, tool output and model-authored response length separate. Do not infer subscription percentages from token counts or compute time. A local compiler can reduce authoring work yet leave response cost unchanged if the full HTML must be emitted again.

### 4. Choose the smallest useful solution

- If a supported inline renderer accepts data alone, prototype it with the existing XML or a small adapter.
- If a generated artifact can enter the preview directly, test a compiler that reads XML, measures text once and emits a standalone player. Check font-dependent wrapping on the phone.
- If self-contained markup must be printed for each response, test shared keyframes with per-element timing variables, a compact SVG and ordinary HTML content. Measure the savings before adding controls. A short manual accordion is the comparison baseline.
- If placement or cost remains unfavorable, retain the hosted player for routine use and state exactly what the best EC alternative achieves.

## Test fixture

```xml
<lesson title="GALOIS THEORY">
  <scene>
    <point>What follows from x³ = 2?</point>
    <comment>Multiply by x to get x⁴ = 2x.</comment>
    <comment>Multiply again to get x⁵ = 2x².</comment>
    <comment>Do all polynomial relations over ℚ follow this way?</comment>
  </scene>
  <scene>
    <point>Why is the cubic enough?</point>
    <comment>Divide any polynomial over ℚ that vanishes at x by its minimal polynomial t³ − 2. The remainder also vanishes at x and has degree below three if nonzero.</comment>
    <comment>Minimality forces the remainder to be zero.</comment>
  </scene>
</lesson>
```

Expect seven reveals counting the two points. Verify actual wrapping before claiming a two-row test. Check that the long comment appears once, earlier comments remain visible when space permits, and pause, resume and replay behave predictably. For a minimal diagnostic, the avatar, themes and navigation can wait.

## Return to the user

Give a short verdict on placement, playback and reuse separately. Include one working demonstration, a compact comparison with measured costs, and a recommendation for routine phone use. Identify what was verified on the phone, what was tested elsewhere and what remains unknown. Keep the live player unchanged during the investigation.
