# Enhanced Chat (EC) plugin specification

Version 1.0 · Proposed private plugin · Implementation handoff

## Purpose

Make “EC vid on this” sufficient in a fresh conversation. Use the topic already under discussion, select a presentation, and deliver it on a phone with minimal setup. The user should only have to describe what changes from one presentation to the next.

Adaptive Teaching controls how a lesson is taught. EC controls how the material is presented. Either can run independently. When combined, honor the teaching sequence, including any requirement to wait for an answer before revealing the next step.

## Invocation and selection

Activate on “Enhanced Chat”, “EC” in a presentation context, “EC vid”, or an explicit request to use this plugin. Leave unrelated uses of EC and ordinary questions alone. A question about a format calls for an answer, not automatic generation.

1. Honor an explicit format and any constraints on content, pacing, or delivery.
2. Resolve “this” from the current exchange. Ask one short question only if essential material is missing or genuinely ambiguous.
3. For an unspecified EC format, choose by the reader’s task below. Use Styled Response for a simple explanation. Do not show a menu unless requested.
4. Load only the chosen pattern’s instructions and required assets. Deliver the result directly. Preserve the active format for “next” and “do another”.

## Compact catalog

Retain the section numbers in the [Presentation Patterns guide](https://docs.google.com/document/d/1cHLefPaju4cUEsoRHXuwuvFSoB4WXDOKsPI60IkX1hg/edit).

| ID | Pattern | Choose when the reader wants to… |
|---|---|---|
| 3 | Slide Deck | Browse a sequence of distinct screens at their own pace |
| 4 | Two-Phase Split | Consider a question or claim before seeing the response |
| 5 | Equation Chain | Trace a derivation through successive equalities |
| 6 | Layered Reveal | Build up one explanation in successive layers |
| 7 | Interactive Accordion | Open individual topics in any order |
| 8 | Interactive Concept Map | Explore relationships among concepts |
| 9 | Step-by-Step Explorer | Move forward and backward through a procedure or proof |
| 10 | Styled Response | Read a concise, visually organized answer |
| 11 | Vertical Scroller | Read a continuous phone-friendly narrative |
| 12 | Interactive Comparative Matrix | Compare several alternatives by common criteria |
| 12A | EC Animated Presentation | Watch a silent sequence unfold automatically with playback controls |

## Packaging and maintenance

Build one private plugin. Keep the entry instructions small enough to contain just the triggers, selection rules, catalog, and pointers. Store each pattern separately. Share theme definitions, content handling, and delivery checks. Keep the full source guides out of routine prompts.

At build time, consult the pattern guide, [Integration guide](https://docs.google.com/document/d/1kWkJcX-1NhATBzItyb8pJGk79SUDAtt_kLFd8A1tDk0/edit), and [Color Schemes](https://docs.google.com/document/d/18guPQ3OJmLp4JP2yyXqqQ5eCB_esKaEOgD2ZtOesXZk/edit). Record the revisions used. Adapt the existing instructions for each pattern and verify against the originals. Keep private materials in the private package or authorized storage.

Verify supported package contents and runtime access before choosing where the compiler lives. Bundle the tested compiler and references if supported. Otherwise retrieve the versioned compiler from the user’s Library on demand. Test this path in a new chat. Report missing dependencies explicitly. Never silently regenerate the engine for each lesson.

## Content and presentation

Keep source text, commentary, ordering, citations, and reveal boundaries independent of styling. Preserve these when switching compatible formats. Flag any meaningful loss of interaction or information. Keep quotations exact and separate from interpretation. Preserve uncertainty, especially when presenting a proposed business strategy as a hypothesis.

Use navy and gold by default, with cream text and readable serif headings. Honor requested themes without changing content or reveal logic. Check narrow portrait screens, wrapped text, contrast, and touch controls.

## Pattern 12A implementation

Start with Library files `ec_avatar.py` and `EC-Avatar-Findings.md`. The latter documents the tested navy-and-gold changes. Check whether those changes are already present, apply once if needed, and retain a tested version.

Write only the lesson for each run. The UTF-8 text format begins with a title and a blank line. Separate scenes with blank lines. Each scene starts with a point followed by one to three comments, one per line. A vertical bar forces a line break. Example input follows.

```text
Psalm 103 · KJV

Bless the LORD, O my soul: and all that is within me, bless his holy name.
The speaker calls on every part of himself to join in praise.

Bless the LORD, O my soul, and forget not all his benefits:
The second call to praise gives memory a job to do.
```

For structured reuse, accept the compiler’s XML form.

```xml
<lesson title="A market hypothesis">
  <scene>
    <point>What might a model provider learn from successful apps?</point>
    <comment>Paying customers demonstrate demand for a particular outcome.</comment>
    <comment>The provider could choose to sell that outcome directly.</comment>
  </scene>
</lesson>
```

- Show the point immediately. Reveal comments in sequence. Use existing word-based timing. Default to silence.
- Allocate three units below the point. A comment occupying 1–3 wrapped lines uses one unit, 4–6 uses two, and 7–9 uses three. Accumulate comments while they fit. When the next comment exceeds remaining space, clear earlier comments and retain the point. Split oversized commentary at a natural boundary before compiling. Never truncate a quotation.
- Keep Back, Pause/Play, Next, and Replay. Stop on the final scene. Ensure readable initial content if scripting fails.
- Compile with `python ec_avatar.py lesson.txt /workspace/short-slug.html` using a fresh output name. Send the generated fragment through the supported inline interactive renderer used for EC accordions. Keep the fragment temporary. Avoid dumping source into chat or opening Code Preview.
- If inline execution is unavailable, identify the limitation and provide a readable sequence in chat. Count playback as verified only after observing automatic advancement and working controls.

### Delivery boundaries

“EC vid” selects 12A. The [hosted Avatar Panels player](../../tools/avatar-panels/README.md) has the professor and theme gear. Those are optional future additions to 12A. Preserve the existing [in-chat video workflow](in-chat-video.md) for custom animation and MP4 requests. Use context to resolve “in chat video” when both workflows are in play. Confirm before publishing externally.

## Acceptance tests

| Request or condition | Passing result |
|---|---|
| Fresh chat with plugin enabled, “EC vid on why the sky is blue” | Timed inline presentation without a setup prompt or manually supplied engine |
| “Psalm 103 KJV, first half, EC vid” | Eleven scenes, verses 1–11 in order, exact verse above and commentary below |
| Three short comments, then a long comment in a separate test | Short comments accumulate. Long comments consume the measured space without clipping |
| Pause, wait, resume, go back, advance, finish, replay on iPhone | Pausing holds the reveal. Replay starts cleanly. No blank stage or hidden controls |
| “Same material as an accordion” | Content and source distinctions survive the switch. Timer is absent |
| “Use Adaptive Teaching and EC. Ask one question at a time.” | The answer stays hidden until the learner responds |
| Plain question or unrelated acronym | No EC presentation |
| Inline scripts blocked | Readable fallback and accurate delivery status |

Before release, smoke-test one example for each catalog entry. Check which references were actually loaded for a simple response and a timed presentation. Record observed results, device, package version, and unresolved issues. Make no usage or cost claims without measurements.

## Suggested implementation order

Start with the catalog, Styled Response, and 12A. Validate the fresh-chat and phone tests first. Add the remaining pattern instructions, verify switching and teaching integration, then record the installed version and any limitations in the Resource Index. This document specifies the proposed plugin and does not establish installation.
