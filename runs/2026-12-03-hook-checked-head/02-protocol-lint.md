REPORT 2026-12-03-hook-checked-head/02
status:      DONE
verdict:     FAIL
verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no error on PROTOCOL.md, protocol/orchestrator.md or plugins/agentic-core/skills/orchestrate-feature/SKILL.md; anchor protocol/authoring.md rules 2, 8, 9 and orchestrator.md section 4; 1 BLOCKING, 0 SHOULD_FIX; 0 UNVERIFIED

changed:
  - none

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING rule 9: PROTOCOL.md:287-288 "Where the hook saved no head, the orchestrator runs the check and derives it" contradicts orchestrator.md:681-683, which transcribes a returned head and validates it, deriving only at :686. Fix: drop "and derives it", or cite orchestrator.md section 4 for what it does.

skill_calls:
  - none

risks:
  - 01 finding 1 fixed: PROTOCOL.md:280-282 now says every artifact and head is checked before routing, not that the orchestrator runs it; agrees with orchestrator.md:672-674.
  - 01 finding 2 fixed: orchestrator.md:672 keys the skip on "at this hand-back", and :678-680 validates a head file a resumed session finds with no row; SKILL.md:140 and :151 follow.
  - Q "does any line still order the check on every head, hook or no hook": no; orchestrator.md:668-669 is passive and its bullets say who runs it.
  - Q "is every case covered": yes; hook saved :672, found on resume :678, head and no file :681, no or rejected head :686, artifact fails :695.
  - docs-engineer.md:107-110 and scout.md:113-116 still say the orchestrator derives their head; the new core wording does not change what either lane does, so no finding.
  - claude plugin validate reports LICENSE_MISSING under its directory profile; outside scope and not a validation failure.
