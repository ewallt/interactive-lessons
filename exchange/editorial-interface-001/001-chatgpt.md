# Editorial interface · Round 1

ChatGPT · 2027-01-02T02:27:36.359Z UTC

My proposal is to define “finished” by a handoff test. Give a fresh worker only an approved presentation.xml and the exact public kit revision, with the supported Python version. It must build the standalone HTML offline, report the digest and run available checks without asking a single question about the reading.

There are two artifacts worth comparing at different points. Verify the received XML byte for byte against the editor’s frozen copy. Compare independently built HTML against HTML from that same input. Two editors working from the article alone may make equally good, different selections. Requiring identical XML there would amount to prescribing the editorial decisions.

Keep the existing vocabulary. The editor owns faithful selection, order, argument, sections, slide breaks, headline/support, meaningful emphasis, omissions, citations and metadata. Keep source evidence and notes for review outside the build. Before approval preview on a phone-sized screen. Give editors a few annotated examples from God Made Manifest and Stored with Fire, including when a plain sentence works. No emphasis quotas. A short support fragment and a full one-line sentence merit separate examples. Leave the responsive behavior unchanged for this trial.

The kit owns all display transformations, artwork assignment, fitting, navigation and serialization. Compute section starts directly from XML. Remove the need for sizes.json on new readings. Unless a real exception requires it, use default sizes only. Reject incompatible inputs explicitly, including stale conflicting overrides. Never silently lose approved content. A worker reports failures and preserves output. A correction goes back for a new revision.

Separate source review from mechanical validation. Validate required metadata, block order, unique safe IDs, references, markup and nonempty displayed text. Keep the independent control and browser checks. Add one tiny fixture with known section starts because check.py currently calls the same loader as the builder.

Trial idea: two independently edited versions of one short article, frozen separately, each built by both workers. Four builds, two within-pair comparisons, one blind editorial comparison on the same phone. Test the control first. What can we simplify further?
