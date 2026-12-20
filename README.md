# Interactive Lessons

Self-paced lessons for studying an idea, experimenting with it, and eventually presenting it on screen. The first lesson asks why conjugating a rotation reverses its direction.

## [Abel–Ruffini proof map](https://ewallt.github.io/interactive-lessons/courses/abel-ruffini/)

Select a step in the 14-step map, follow its dependencies, or use Review to recall the reasoning before revealing it. The [course specification](courses/abel-ruffini/spec.md) includes acceptance checks.

## Run the first lesson

From the repository root, run `python3 -m http.server 8080 --bind 127.0.0.1` and open [the catalog](http://127.0.0.1:8080/). Select **Conjugating a rotation**. Use HTTP because the browser loads modules and a JSON lesson. No build, package installation, or API key is required.

In **Explore**, tap c, s₁, c. Read the three images in the last row. Reset and tap s₂. Which columns agree? Switch back to the guided lesson to resume your place.

## Read or extend

- [Lesson specification and independent answer key](subjects/mathematics/galois/lessons/conjugating-a-rotation/spec.md)
- [Principles](docs/constitution.md) · [Architecture](docs/architecture.md) · [Roadmap](docs/roadmap.md)
- [From conversation to lesson](docs/workflows/conversation-to-lesson.md) · [Contributor instructions](AGENTS.md)
- [Validation](docs/workflows/validation.md) · [Presentation plan](docs/standards/presentation-mode.md)

Run `node --test tests/*.test.js` with Node 22 or newer. Browser checks are separate.

## Hosting

This tree can be served as static files. For GitHub Pages select the main branch and /(root) in Settings → Pages. Preserve relative links and .nojekyll. Test the nested lesson URL after publishing. Keep personal notes and unpublished sources out of this repository.

## Licensing

No project-wide reuse license has been selected. Review permissions before redistributing material.
