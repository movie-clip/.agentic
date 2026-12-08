REPORT 2026-12-08-inputs-named-sections/02
status:      DONE
verdict:     PASS
changed:
  - runs/2026-12-08-inputs-named-sections/02-protocol-lint.md — this re-lint report

verification:
  command:   claude plugin validate ./plugins/agentic-core; then check_report.py on this artifact --lane protocol-lint
  result:    PASS
  detail:    plugin validate: Validation passed (no frontmatter errors). Anchor: authoring.md rules 2,8,9 against PROTOCOL.md, protocol/*.md, all 10 agents/*.md, skills SKILL.md. 0 BLOCKING; 01 Finding 1 resolved. 1 SHOULD_FIX (rule 8). 2 UNVERIFIED premises.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - RESOLVED, 01 Finding 1 (rule 9): PROTOCOL.md:108 "Where your agent file tells you to read an input in full, the agent file wins" states which wins for producer.md:273-275 and protocol-linter.md:102.
  - SHOULD_FIX, authoring.md § "Writing for the reader you actually have": PROTOCOL.md:106-108 is 207 characters, over the 200 limit; trim e.g. "not the whole file" to reach it. One fact (rule plus exceptions), so only length remains.
  - PASS, 01 Finding 2 fact count: PROTOCOL.md:109-110 moves the Grep method to its own bullet; its fallback names its own case ("Where a name matches no heading"), as authoring.md:257-258 allows.
  - PASS, no new contradiction: orchestrator.md:769-771 and :840-841 (writer side) and grill-plan SKILL.md:22-23 (orchestrator's own read) neither conflict with the clause nor are inputs reads.

skill_calls:
  - none

risks:
  - UNVERIFIED: that design-plan names relayed with § (orchestrator.md:761 `§ contract`) are markdown headings; if they are TECHNICAL PLAN keys (tech-lead.md), they hit the whole-file fallback, which is safe but costs the saving.
  - UNVERIFIED: how a lane matches a § name to a heading such as `## 2. Shape 1 — the work order` for `§ 2`; PROTOCOL.md:109-110 does not say whether a partial or numeric match counts.
  - reviewer.md:32 reads the story end to end; it arrives in `story:`, not `inputs`, so no conflict, and the new clause would cover it if an order also listed the story with §.
  - Order scope names PROTOCOL.md and plugin.json by repo-relative path, as authoring.md:403-405 requires; plugin.json is a version bump only, not judged further.
