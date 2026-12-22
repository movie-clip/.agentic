WORK ORDER 2026-12-22-agents-agree-with-protocol/01
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-agents-agree-with-protocol
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-agents-agree-with-protocol\01-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.35 edit to seven agent files satisfies the authoring rules, and whether each changed passage now agrees with the protocol text it concerns.

scope:
  - plugins/agentic-core/agents/scout.md
  - plugins/agentic-core/agents/docs-engineer.md
  - plugins/agentic-core/agents/producer.md
  - plugins/agentic-core/agents/tech-lead.md
  - plugins/agentic-core/agents/designer.md
  - plugins/agentic-core/agents/quantitative-researcher.md
  - plugins/agentic-core/agents/reviewer.md

inputs:
  - C:\projects\investments\.agentic\PROTOCOL.md   § 4 (the head, and the paragraph on lanes with no `Bash`)
  - C:\projects\investments\.agentic\protocol\orchestrator.md   § 2 (the phases table), § 4 "Validate every artifact, derive every head", § 8
  - C:\projects\investments\.agentic\plugins\agentic-core\skills\grill-plan\SKILL.md   the paragraph "Why the orchestrator does this and not the lane"
  - C:\projects\investments\.agentic\scripts\hooks\report_head_gate.py   the hold that hands a lane the derived head

definition_of_done:
  - The edit is judged against every rule of authoring.md that applies. The edit is: `git -C C:\projects\investments\.agentic diff -- plugins/agentic-core/agents` (seven files).
  - scout.md and docs-engineer.md: the verdict says whether the new head paragraph agrees with PROTOCOL.md § 4 and with orchestrator.md § 4, and whether any sentence left in either file still says the orchestrator derives the head before routing.
  - producer.md and tech-lead.md: the verdict says whether each `description:` and the producer's "front door" sentence agree with the `framing`, `specification` and `design` rows of orchestrator.md § 2, and whether the frontmatter of all seven files still parses.
  - producer.md § Tickets: the verdict says whether the sentence on who commits agrees with orchestrator.md § 8, for a project with a tracker and for one without.
  - tech-lead.md, designer.md, quantitative-researcher.md, reviewer.md: the verdict says whether "report `BLOCKED`" for a missing mode or story path agrees with what the core says `BLOCKED` is for.
  - scout.md, opening line: the verdict says whether it agrees with the file's `tools:` line and its "Required output format" section.
  - The report names every file in scope by its repo-relative path in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - Do not judge lines the diff does not touch, except where one disagrees with a line the diff adds.
  - Do not judge the project-specific lines in quantitative-researcher.md, reviewer.md and producer.md (a repo path, trust-state checks, "this project"): they are the subject of the next version, v0.10.36.
  - Do not judge whether the producer should be dispatched more or less often: the phases table decides that, and it is not in scope.

verification:  claude plugin validate plugins/agentic-core
