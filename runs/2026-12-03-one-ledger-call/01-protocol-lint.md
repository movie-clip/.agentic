REPORT 2026-12-03-one-ledger-call/01
status:      DONE
verdict:     FAIL
verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no error on protocol/orchestrator.md or plugins/agentic-core/skills/orchestrate-feature/SKILL.md; anchor protocol/authoring.md rules 2, 8, 9 plus unchanged orchestrator.md text; 5 BLOCKING, 0 SHOULD_FIX; 2 UNVERIFIED

changed:
  - none

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING rule 9 (Two instructions may not disagree): orchestrator.md:103-108 says write the row "before you read the artifact" and in the same edit as next:; new :166 says route first, then one call. Fix: rewrite :103-108 to the new order (route, then the one call, before dispatch or reply).
  - BLOCKING rule 9: orchestrator.md:453 step 7 "Record the head and absorb its output — § 1 for the row" still puts the record before routing. Fix: reorder to "Absorb the head (§ 4), then record it in one ledger call (§ 1)".
  - BLOCKING rule 9: orchestrator.md:450-451 step 5 "Write the ledger before you spend — phase:, next:" is a second ledger write per cycle; nothing says the head's call discharges it. Fix: state that the head's one call is the step-5 write when it already set phase and next for that dispatch.
  - BLOCKING rule 9: orchestrator.md:169 "Where no head file was saved, write the row at once, alone" is unbounded: § 4 :677-679 and SKILL.md:140 have the orchestrator write the head file itself. Fix: name the cases (LOST, INVALID) at :169.
  - BLOCKING rule 2 (One rule, one home) and rule 9: SKILL.md:148 and :154-157 restate § 1's rule without the :169 exception. Fix: cut :154-157 to a citation of orchestrator.md § 1 "One call per head", and end :148 with "(LOST or INVALID: § 1)".

skill_calls:
  - none

risks:
  - UNVERIFIED: that the handback hook (scripts/hooks/report_head_gate.py) writes <nn>-head.txt on every passing handback; orchestrator.md:163 asserts it, I did not read the hook.
  - UNVERIFIED: that ledger.py accepts --open and --close repeated in one call; --help lists the ops and says they apply together, but I did not run it.
  - Answer to "does any unchanged line still say row before routing, or more than one call per head": yes, orchestrator.md:105-108, :453, and :450-451.
  - Answer to "is the head order validate, route, one call, dispatch or reply unambiguous": no; orchestrator.md:105-108 and :453 put the row before routing.
  - The § 3 resume sentence (orchestrator.md:613-616) and § 3 "A stop ends with its question" (:466-467) agree with the new rule; no finding.
  - claude plugin validate reports LICENSE_MISSING under its directory profile; outside scope and not a validation failure.
