REPORT 2026-12-03-one-ledger-call/02
status:      DONE
verdict:     PASS
verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no error on protocol/orchestrator.md or plugins/agentic-core/skills/orchestrate-feature/SKILL.md; anchor protocol/authoring.md rules 2, 8, 9 plus unchanged orchestrator.md text; 0 BLOCKING, 0 SHOULD_FIX; 0 UNVERIFIED

changed:
  - none

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F1 withdrawn by the narrowing: orchestrator.md:105-108 (row before reading the artifact) now agrees with new :166-167 ("still before you read the artifact").
  - F2 withdrawn: orchestrator.md:453 step 7 "Record the head and absorb its output" matches the restored order, record first.
  - F3 fixed: orchestrator.md:169-170 says the call that records a head is the step-5 write (:450-451) when it sets phase: and next: for the next dispatch.
  - F4 withdrawn: the "no head file was saved" bullet is gone; LOST and INVALID stay with their own sections (:123-144, :691-700).
  - F5 fixed: SKILL.md:154-158 restores "The ledger row is the event" and cites orchestrator.md § 1 for the added sentence; no exception is left out, since none remains.

skill_calls:
  - none

risks:
  - Answer to "does any line tell the orchestrator to write the ledger twice at a head when the hand-back gave everything": no; step 5 is discharged by orchestrator.md:169-170.
  - Answer to "is the order at a head unambiguous": yes; SKILL.md:140-141 validate, then one call before reading, then a second call only for what the artifact adds (orchestrator.md:168).
  - No new contradiction: the resume sentence (orchestrator.md:611-619) and "A stop ends with its question" (:466-467) agree with the changed lines.
  - Checked, not relayed: report_head_gate.py:283-316 saves <nn>-head.txt only after both checks pass; ledger.py:367 collects every repeated flag into one ops list.
  - claude plugin validate reports LICENSE_MISSING under its directory profile; outside scope and not a validation failure.
