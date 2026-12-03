REPORT 2026-12-03-host-check-read/01
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; git diff; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no parse error (one directory-profile LICENSE notice, not in scope); judged protocol/orchestrator.md, protocol/authoring.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md against authoring.md and the unchanged PROTOCOL.md, gates.md, orchestrator.md, SKILL.md text and check_report.py/ledger.py; 3 BLOCKING (rule 9), 1 SHOULD_FIX (rule 8); 3 UNVERIFIED premises

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F1 BLOCKING, authoring.md § "Two instructions may not disagree": SKILL.md:252 (unchanged) requires every gate in `gates:` to have a verdict or `skipped (<why>)`; SKILL.md:259 and orchestrator.md:953 write `check <name> not read`, and orchestrator.md:931 calls the check a gate. A run with no read fails one line or the other.
  - F1 also: orchestrator.md:624 (unchanged) ends the loop only when every gate in `gates:` carries a verdict or a reason; `not read` gives no reason.
  - F1 fix: spell the entry so both hold, e.g. `check <name> skipped (not read: <why>)` at orchestrator.md:953 and SKILL.md:259; or reword SKILL.md:252 to name `not read` as the host check's allowed entry.
  - F2 BLOCKING, rule 9: when the last verdict read was red (fixed later, final commit never read), SKILL.md:259 says `gates:` carries that last verdict; orchestrator.md:943-953 spells only green and `not read`, and SKILL.md:235 says red goes to the lane, not to `gates:`.
  - F2 fix: in orchestrator.md § 8 "At close", state the close entry as the last verdict read, `check <name> PASS|FAIL (<short sha>)`, or the no-verdict entry; make SKILL.md:235 agree.
  - F3 BLOCKING, rule 9: orchestrator.md:973 says never trigger a check on the host; orchestrator.md:887 grants the push and :950 / SKILL.md:236 order marking ready, and on a host a push or ready-marking is what starts the required check.
  - F3 fix: reword orchestrator.md:973 to the manual action, e.g. "You never re-run, cancel or start a check by hand; a check your push starts is the host's."
  - F4 SHOULD_FIX, authoring.md § "Writing for the reader you actually have": orchestrator.md:945-949 (Red) carries three facts: dispatch to reproduce, FAIL routing, the unreproducible stop. Split into one bullet each.
  - F4 also: orchestrator.md:950-953 (At close) carries three facts: ready whatever the state, what the report names, the `not read` entry. Split, or fold the last into F2's fix.
  - DoD Q1 (when/green/red/running/never read/never wait from § 8 and the skill): no. Fails at orchestrator.md:950-953 with SKILL.md:259, the `gates:` entry when the last verdict was red (F2). The rest is answered.
  - DoD Q2 (new `gates:` entry vs unchanged rules): yes, SKILL.md:252 and orchestrator.md:624 (F1). orchestrator.md:194-198 is scoped to gates declared under `verify`, so the green entry with no Artifacts row does not break it.
  - DoD Q3 (ready whatever the check's state vs gates.md § 3): no. gates.md:61-63 is kept: ready is not merge, a human merges (orchestrator.md:971), and branch protection (authoring.md:460-462) enforces the required check.
  - Judged not a finding: the read goes in the same response as the head's ledger call (orchestrator.md:937), so green arrives after it; recording it in the next ledger write satisfies orchestrator.md:166-168.
  - Judged not a finding: dispatching a lane that already passed to reproduce a red is stated outright in § 8, so it does not collide with gates.md § 4 "Re-run only the gate that failed".
  - authoring.md:470, 484, 487-489: no finding. The row is data, the paragraph cites § 8 instead of restating it, and "copies the rows" fits an optional row.

skill_calls:
  - none

risks:
  - UNVERIFIED: that the `github` MCP server the tracked project uses exposes a read of a pull request head commit's check status; I opened no bound repo and no server.
  - UNVERIFIED: that the failing job's name, which § 8 puts in the reproducing order, is readable through that same server.
  - UNVERIFIED: that a host's required check maps to the single `<name>` the `check` row holds; a host may list several required checks.
  - check_report.py:720 matches a gate by whole name anywhere on `gates:`; a check named like a verify gate (e.g. `review`) would be read as that gate's entry. Mechanical, not authoring.
  - plugin validate printed LICENSE_MISSING and ICON_MISSING directory notices against plugin.json; not a parse error and not in scope.
