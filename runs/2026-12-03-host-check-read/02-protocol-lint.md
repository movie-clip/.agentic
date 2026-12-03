REPORT 2026-12-03-host-check-read/02
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; git diff; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no parse error; judged protocol/orchestrator.md, protocol/authoring.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md against authoring.md, PROTOCOL.md, gates.md and unchanged orchestrator.md/SKILL.md text; F1-F4 closed; 0 BLOCKING, 1 SHOULD_FIX (rule 8); 3 UNVERIFIED premises

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F1 closed: orchestrator.md:954 and SKILL.md:259 now write `check <name> skipped (not read)`, which meets SKILL.md:252 (`skipped (<why>)`), orchestrator.md:196 (skipped and the reason) and orchestrator.md:624 (a verdict or a reason).
  - F2 closed: orchestrator.md:943-945 spells both PASS and FAIL entries and replacement; :952-953 keeps the last verdict, green or red; SKILL.md:235 and :259 agree.
  - F3 closed: orchestrator.md:976-977 forbids re-run, cancel and manual start, and leaves push-started checks to the host; no longer contradicts the push at :887 or ready-marking at :952 / SKILL.md:236.
  - F4 closed: the Red bullet is two (orchestrator.md:946-951) and the close bullet three (:952-956), each one fact.
  - F5 SHOULD_FIX, authoring.md § "Writing for the reader you actually have": orchestrator.md:935-937 "When to read" is 214 characters and two facts (when to read; send it with the head's ledger call). Split into two bullets. Part of the edit, not of the fixes; slot 01 missed it.
  - DoD Q (a `check <name> FAIL (<short sha>)` left on `gates:` at close vs unchanged rules): no. See the four bullets below.
  - orchestrator.md:194-196 (verdict must match its Artifacts row) covers gates declared under `verify`; the check row is not one, and check_report.py:706-729 reads only profile gates.
  - orchestrator.md:624 asks a verdict or a reason; FAIL is a verdict. gates.md:64 "Your FAIL blocks close-out" addresses a gate lane's own verdict, not the host's check.
  - orchestrator.md:579 "Re-run that gate" does not collide with the new "never re-run" at :976: :948 routes the reproducing lane's FAIL through § 3, so § 3 re-runs that lane; the host re-runs on the fix's push.
  - A FAIL can stand at close only for an earlier commit: every red read is dispatched (:946) or stops the run (:949), so close never follows an unrouted red; the sha says which commit.
  - Judged not a finding: ready-marking (:952, SKILL.md:236) may start a host check; "never start one by hand" (:976) names a manual trigger, and the order to mark ready is explicit, so a lane is not left choosing.
  - Judged not a finding: SKILL.md:142, :235, :259 and :271 cite § 8 and add no rule § 8 lacks; authoring.md:470-489 unchanged since slot 01's no-finding.

skill_calls:
  - none

risks:
  - UNVERIFIED: that the `github` MCP server a tracked project uses can read a pull request head commit's check status; I opened no bound repo and no server.
  - UNVERIFIED: that the failing job's name, which orchestrator.md:947 puts in the reproducing order, is readable through that same server.
  - UNVERIFIED: that a host's required check maps to the single `<name>` the `check` row holds; a host may require several.
  - I did not re-run the author's ledger.py / --require-heads scratch test; I read check_report.py:706-729, which accounts only for the profile's verify gates.
  - plugin validate printed LICENSE_MISSING and ICON_MISSING directory notices against plugin.json; not a parse error and not in scope.
