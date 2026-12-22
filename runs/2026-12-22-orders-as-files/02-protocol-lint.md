REPORT 2026-12-22-orders-as-files/02
status:      DONE
verdict:     PASS

changed:
  - runs/2026-12-22-orders-as-files/02-protocol-lint.md — this lint report

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    Validation passed, exit 0. Judged protocol/orchestrator.md (v0.10.33 diff). Finding 1 of slot 01 cleared. Anchor: authoring.md, against PROTOCOL.md, gates.md and 2 SKILL.md. 0 BLOCKING, 0 SHOULD_FIX, 0 UNVERIFIED.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - Finding 1 of 01-protocol-lint.md is cleared: protocol/orchestrator.md:877 now names `tracker.md` under § 8, which agrees with :34, :1011 and orchestrate-feature SKILL.md:226.
  - The whole edit (protocol/orchestrator.md:828-831 and :874-878) was judged again and the fix caused no new disagreement. see § What was compared

skill_calls:
  - none

risks:
  - The run's ledger has an empty `## Rounds` table although slot 01 failed and was fixed. `gates.md` § 4 keeps the round count there; run.md is outside `scope`, so this is not part of the verdict.
  - The validator also prints a missing LICENSE and a missing icon for the plugin directory. Neither changes its result, and both are outside `scope`.

## Orchestrator brief
- PASS. Finding 1 is cleared and there are no new findings; no `Open` row is owed from a finding.
- § What was compared: each changed line, what it was read against, and the result.

## What was compared

| Changed text | Read against | Result |
|---|---|---|
| :877 `tracker.md` in the § 7 list | orchestrator.md § 1 tree (:34), § 8 (:1011, :1022); SKILL.md:22-25 and :226 | agrees; the § 8 citation is right for both `tracker.md` and the check log |
| :874-878, the list as a whole | the main session's run-dir writes in orchestrator.md § 1, § 3, § 4, § 5, § 8 and in both SKILL.md files | every named file those texts tell it to write is in the list |
| :876 `00-requirement.md` | § 1 `request:`, § 5 relay rule, SKILL.md:87-90 | agrees; a path for `inputs`, and the ledger still holds the request |
| :828-829, an order is a file | core § 2; orchestrator.md § 3 (resumed lane), § 4 (`INVALID` retry); grill-plan § 3; `usage.py` `ORDER_FILE` | agrees; a resumed lane still takes a new slot, and the name matches the script |
| :830-831, dispatch text binds nothing | core § 2; orchestrator.md § 5; SKILL.md:117-126 | agrees |
| Second home for any of it | grep of protocol/ and plugins/ | none; SKILL.md cites § 6 and § 7 |
| Layer, placement, bullet length, provenance | authoring.md § "The four-layer split", § "One rule, one home", § "Writing for the reader you actually have" | pass |

Rules 3 to 7 do not apply: the edit touches no frontmatter, pack, index or
command.
