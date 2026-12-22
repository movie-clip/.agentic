WORK ORDER 2026-12-22-orders-as-files/02
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-orders-as-files
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-orders-as-files\02-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.33 edit to protocol/orchestrator.md satisfies protocol/authoring.md, after the fix to the one finding of slot 01.

scope:
  - protocol/orchestrator.md

inputs:
  - C:\projects\investments\.agentic\runs\2026-12-22-orders-as-files\01-protocol-lint.md   § Finding 1
  - C:\projects\investments\.agentic\protocol\orchestrator.md   § 6. Writing a work order, § 7. Never do a lane's work yourself
  - C:\projects\investments\.agentic\protocol\authoring.md
  - C:\projects\investments\.agentic\PROTOCOL.md   § 2. Shape 1 — the work order (what you receive)

definition_of_done:
  - The verdict says whether the § 7 list, as it now stands, clears Finding 1 of 01-protocol-lint.md. The fix names `tracker.md` in the list, beside the check log, both under § 8.
  - The whole edit is judged again against every rule of authoring.md that applies to a protocol file, so a new disagreement the fix caused is found. The edit is: `git -C C:\projects\investments\.agentic diff -- protocol/orchestrator.md`.
  - The report names protocol/orchestrator.md by its repo-relative path in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - Do not judge lines of orchestrator.md the diff does not touch, except where one disagrees with a line the diff adds.
  - Do not judge whether lanes should be told about the file form in PROTOCOL.md § 2; slot 01 filed that as a risk and the edit leaves the core alone on purpose.

verification:  claude plugin validate plugins/agentic-core
