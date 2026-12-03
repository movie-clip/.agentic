REPORT 2026-12-03-parallel-runs/02
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; git diff -- protocol plugins/agentic-core/skills
  result:    PASS
  detail:    validate passed (0 errors; LICENSE/icon directory notes only). F1-F4 resolved. 0 BLOCKING, 0 SHOULD_FIX in protocol/orchestrator.md and plugins/agentic-core/skills/orchestrate-feature/SKILL.md. Anchor: authoring.md, gates.md. 1 premise UNVERIFIED.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F1 resolved: orchestrator.md:895-898 hard limit now carries the merge-commit exception in the same bullet as the rule (authoring.md § "Two instructions may not disagree").
  - F2 resolved: orchestrator.md:867-868 split the clean merge by whether it touches a lane-changed file; :874-878 states which reading of gates.md § 4 holds for the merge; § 3 step 4 (:538-539) cites it.
  - F3 resolved: orchestrator.md:870 re-runs every gate that read what the resolution changed, not one named gate.
  - F4 resolved: one-live-run rule has one home, orchestrator.md:250-264; "leave it" (:245-246) defers to it, § 8 (:846-847) and SKILL.md:84-85 cite it without restating.
  - Slot 01 risk on the Close report list is resolved: SKILL.md:258 names the untested-merge line and cites orchestrator.md § 8.
  - Note, no finding: SKILL.md:224 says to route "any conflict" by § 8's table; the table's clean-merge rows (commit, push, gate re-runs) apply too. "act on the result as § 8's table says" would cover all four rows.

skill_calls:
  - none

risks:
  - UNVERIFIED: git refuses to check out a branch another worktree holds (orchestrator.md:857 "a second checkout cannot hold it"); not run here.
  - Out of scope: authoring.md:483 tracker block example reads "branch `<issue>-<slug>` from `main`"; § 8 (:855-858) now cuts from `<remote>/<default>`. Profiles copying the example may read as a local-main cut.
  - Untracked projects: § 1 (:253-261) lets a new run build beside a parked run whose work is uncommitted on disk; the § 8 tree checks that would catch it apply only to tracked projects. Design, not a lint finding.
