# Security Policy

Supported version: v0.1.0, the initial public release.

Known limits: audio chunks and the full transcript are uploaded to a third party with no warning, consent prompt, redaction, retention note or local model option, despite the plan calling the tool localized. Temp chunks sit in the system temp folder during the run and survive a hard kill. A failed chunk is silently omitted from the transcript, verified. Formatting can rewrite wording with no preservation rule or validation. Outputs overwrite existing transcripts silently with no provenance. Do not use it on sensitive recordings without consent and a reviewed data path.

Report vulnerabilities through the repository issue tracker without sensitive details, or contact the maintainer through his public profile.
