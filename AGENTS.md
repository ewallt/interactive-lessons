# Working on Interactive Lessons

For illustrated readings, follow [the reading guide](illustrated-readings/README.md) instead of the lesson template, lesson.json and course validation steps. Keep existing publications intact.

1. Read docs/constitution.md, docs/architecture.md, and the relevant subject conventions. Find the nearest spec.md and read the decisions it relies on.
2. Start a lesson from docs/templates/lesson-spec.md. Write one worked example and independent acceptance values before implementing the view. Preserve the author's notation. Ask about unresolved interpretive choices.
3. Reuse components by importing their modules. Keep subject claims in the subject tree, step wording in lesson.json and rendering in views. Preserve existing lesson URLs.
4. Update code, examples, tests and specs together. Document consequential changes using docs/templates/decision-record.md. Keep proposed features clearly marked.
5. Follow docs/workflows/validation.md. Report the exact checks run and any untested device assumptions. Do not publish personal conversations, private notes, tokens, or unlicensed media. Review the staged diff before publishing.
