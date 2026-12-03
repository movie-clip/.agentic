REPORT 2026-12-03-stale-doc-not-carried/01
status:      DONE
verdict:     PASS
changed:
  - none
verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, 0 parse errors. Linted protocol/orchestrator.md and plugins/agentic-core/skills/orchestrate-feature/SKILL.md against protocol/authoring.md. 0 BLOCKING, 0 SHOULD_FIX. 0 premises UNVERIFIED.
contract_notes:
  - none
pack_corrections:
  - none
handoff:
  - none
skill_calls:
  - none
risks:
  - none

## Orchestrator brief
Verdict PASS, no findings.
- § Checked: each contradiction check the order named, with the line that holds against the new text.

## Checked
Changed passages: protocol/orchestrator.md:309-313 ("A stale doc is not carried") and SKILL.md:248, the new Close checklist line.

- **Layer and home (rules 1, 2).** The rule lives in one file, orchestrator.md § 1, and is for the dispatcher only. It names no repo path and no lane the project declares; `close` is a phase that § 2 fixes. SKILL.md:248 is a check that defers to "a reason § 1 allows", matching the skill's bare-§ citations at :99 and :126.
- **§ 1 on CARRIED (orchestrator.md:297-300, :323).** "Carry it only when the edit needs the human's decision, or the request ruled it out" narrows CARRIED to "the human is owed something". The dismissal route at :294-297 is untouched, so no contradiction.
- **§ 3 budget, re-plans and ceiling (orchestrator.md:519-528, :577).** The new rule does not exempt the extra close order from the budget. At `spent == budget` it still needs a `## Replans` row. At twice the original budget, :524 "regardless of how close the work feels" already states which instruction wins.
- **§ 3 "The loop ends when every phase is accounted for" (orchestrator.md:604-606).** It requires every remaining Open row to be deliberately CARRIED. The new rule decides which stale-doc rows may be carried, and SKILL.md:246-248 discharge both together. These agree.
- **§ 7 (orchestrator.md:834-836).** The fix is a work order, not a main-session edit. These agree.
- **gates.md § 3, PROTOCOL.md § 5 (non-blocking findings reach the human through `Open`).** The new rule is triggered only by the close lane reporting an out-of-scope path, not by a gate's SHOULD_FIX. A gate finding's route is unchanged.
- **packs.md steps 3-4.** A stale pack found by the close lane arrives as a `pack_corrections` entry (core § 1). It is appended to pack-corrections.md, so the second close order is the pack-corrections order step 3 calls "the only order in which a lane may write a pack". Step 4's unapplied corrections are the contradicting-entry case, which needs the human's decision. These compose.
- **docs-engineer.md:52 ("Work outside it stops and reports").** This is the report that creates the row, so the new rule consumes it and does not contradict it.
- **Skill Close section.** The :246 "every remaining Open row is CARRIED", :247 leftover, and :248 stale-doc lines do not direct different actions. The report line :266 "CARRIED rows" still covers what may be carried.
- **Bullet style (rule 8).** The orchestrator.md paragraph is five sentences, one fact each. SKILL.md:248 is under 200 characters, shaped like its neighbours.
- Anchor: authoring.md, which is not under edit. Neither scoped file has frontmatter, so rules 3, 4 and 7 do not apply.
