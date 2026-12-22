WORK ORDER 2026-12-22-history-and-stale-text/01
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-history-and-stale-text
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-history-and-stale-text\01-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.37 edit to six network files satisfies the authoring rules, and whether it removes history and stale text without removing or changing a rule.

scope:
  - protocol/authoring.md
  - protocol/orchestrator.md
  - protocol/packs.md
  - plugins/agentic-core/agents/tech-lead.md
  - plugins/agentic-core/skills/agentic-protocol/SKILL.md
  - plugins/agentic-core/skills/orchestrate-feature/SKILL.md

inputs:
  - C:\projects\investments\.agentic\protocol\authoring.md   § Writing for the reader you actually have, § One rule, one home, § Choosing a model for an agent
  - C:\projects\investments\.agentic\protocol\orchestrator.md   § 1 (the passages the diff touches), § 2, § 3 (the budget), § 6, § 7
  - C:\projects\investments\.agentic\plugins\agentic-core\agents   the ten agent files, as the anchor for the removed § "Degrading gracefully"

definition_of_done:
  - The edit is judged against every rule of authoring.md that applies. The edit is: `git -C C:\projects\investments\.agentic diff -- protocol plugins/agentic-core/agents plugins/agentic-core/skills` (six files).
  - For each hunk, the verdict says whether it removes only history, a comparison with a design that no longer exists, or a claim that is no longer true, or whether a rule, a reason that changes behaviour, or a step went with it. A lost rule is a finding and names the rule.
  - orchestrate-feature/SKILL.md: the verdict says whether any of the ten agent files is a stub, and whether anything the removed § "Degrading gracefully" required is still required somewhere a reader of the skill reads (orchestrator.md § 7 on work done in the main session and `dispatched: 0`).
  - authoring.md § "Thinking and `maxTurns`": the verdict says whether the new paragraph agrees with the rest of § "Effort is the second dial, and it is not the model", and whether any other file still says a session's thinking setting reaches a lane. It makes no claim about a default; do not look one up.
  - authoring.md, the `haiku` row: the verdict says whether the reworded sentence still agrees with the paragraph it points at.
  - tech-lead.md, item 7: the verdict says whether the reworded sentence gives the same instruction for a story whose plan maps every criterion to a test.
  - The verdict says whether any cross-reference by section name or number in the network files, or in the `evals/` cases, now points at text the diff removed or renamed (the heading "Two things `effort` does not control" became "Thinking and `maxTurns`"; § "Degrading gracefully" is gone).
  - The report names every file in scope by its repo-relative path in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - Do not judge lines the diff does not touch, except where one disagrees with a line the diff adds or points at text it removed. The length of orchestrator.md and its remaining worked examples are the subject of ROADMAP 4c, not of this change.
  - Do not judge whether `Never fable` in authoring.md needs a reason: filed by the audit for the owner.
  - Do not judge the over-length bullets already in authoring.md (TECH-DEBT.md TD-03).

verification:  claude plugin validate plugins/agentic-core
