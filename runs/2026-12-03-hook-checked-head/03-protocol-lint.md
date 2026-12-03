REPORT 2026-12-03-hook-checked-head/03
status:      DONE
verdict:     PASS
verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no error on PROTOCOL.md, protocol/orchestrator.md or plugins/agentic-core/skills/orchestrate-feature/SKILL.md; anchor protocol/authoring.md rule 9 and orchestrator.md section 4; 0 BLOCKING, 0 SHOULD_FIX; 0 UNVERIFIED

changed:
  - none

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - 02 finding fixed: PROTOCOL.md:287-288 now reads "Where the hook saved no head, the orchestrator runs the check"; it no longer says derive, so it agrees with orchestrator.md:681-683 (transcribe, then validate) and :686 (derive only on no or rejected head).

skill_calls:
  - none

risks:
  - No new contradiction: the sentence names who runs the check, not how; orchestrator.md:678-680 adds the resume case on top, and that does not change what the core sentence directs.
  - Carried from 01 and 02, untouched by this diff: both 01 findings fixed; no line orders the check on every head; all five cases covered at orchestrator.md:672, :678, :681, :686, :695.
  - docs-engineer.md:107-110 and scout.md:113-116 still say the orchestrator derives their head; out of scope and no lane acts differently on it.
  - claude plugin validate reports LICENSE_MISSING under its directory profile; outside scope and not a validation failure.
