REPORT 2026-12-03-hook-checked-head/01
status:      DONE
verdict:     FAIL
verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no error on protocol/orchestrator.md or plugins/agentic-core/skills/orchestrate-feature/SKILL.md; anchor protocol/authoring.md rules 2, 8, 9, PROTOCOL.md section 4, scripts/hooks/report_head_gate.py; 2 BLOCKING, 0 SHOULD_FIX; 0 UNVERIFIED

changed:
  - none

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING rule 9: orchestrator.md:674 "do not run it a second time" contradicts PROTOCOL.md:279-282, which every role reads: "The orchestrator validates every artifact and derives every head before routing from it". Fix: add PROTOCOL.md to scope; say the hook's saved file is that check, and the orchestrator runs it only where no file was saved.
  - BLOCKING rule 9 (carve-out broader than its grant): orchestrator.md:672 and SKILL.md:140 key the no-recheck case on the file being on disk; a resumed session also finds head files it transcribed but never checked (:678-680, :614). Fix: limit it to a file the hook saved this hand-back, and check any other file.

skill_calls:
  - none

risks:
  - Q "is there still a line that tells the orchestrator to run the check on every head, hook or no hook": yes, PROTOCOL.md:279-282.
  - Q "is every case still covered": yes; hook file :672, head with no file :678, no or rejected head :683, artifact fails :692.
  - The hook's release after two holds exits with no file saved (report_head_gate.py:132-135), so that case falls to orchestrator.md:678; covered.
  - Pre-existing, not introduced here: docs-engineer.md:107-110 and scout.md:113-116 say the orchestrator derives their head with --emit-head; since v0.10.16 a hook-saved head is not derived over.
  - check_report.py --require-heads re-checks each head against its artifact at close-out (check_report.py:1611-1625 with :456-457), so an unchecked head is caught by close at the latest.
  - claude plugin validate reports LICENSE_MISSING under its directory profile; outside scope and not a validation failure.
