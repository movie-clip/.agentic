WORK ORDER 2026-12-22-orders-as-files/01
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-orders-as-files
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-orders-as-files\01-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.33 edit to protocol/orchestrator.md satisfies protocol/authoring.md.

scope:
  - protocol/orchestrator.md

inputs:
  - C:\projects\investments\.agentic\protocol\orchestrator.md   § 6. Writing a work order, § 7. Never do a lane's work yourself
  - C:\projects\investments\.agentic\protocol\authoring.md
  - C:\projects\investments\.agentic\PROTOCOL.md   § 2. Shape 1 — the work order (what you receive)

definition_of_done:
  - The edit is judged against every rule of authoring.md that applies to a protocol file. The edit is: `git -C C:\projects\investments\.agentic diff -- protocol/orchestrator.md` (two bullets added in § 6, one sentence changed in § 7).
  - The verdict says whether the two new § 6 bullets, or the changed § 7 list, disagree with any instruction the orchestrator also reads: the rest of orchestrator.md, PROTOCOL.md, and plugins/agentic-core/skills/orchestrate-feature/SKILL.md.
  - The verdict says whether either new rule already has a home in another protocol file or skill.
  - The report names protocol/orchestrator.md by its repo-relative path in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - Do not judge lines of orchestrator.md the diff does not touch, except where one disagrees with a line the diff adds.
  - Do not judge whether lanes should be told about the file form in PROTOCOL.md § 2; the edit leaves the core alone on purpose. Name it as a risk if you see a lane that would act wrongly.

verification:  claude plugin validate plugins/agentic-core
