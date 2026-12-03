REPORT 2026-12-03-stop-question/01
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; then python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate: Validation passed, 0 frontmatter errors. Judged protocol/orchestrator.md and plugins/agentic-core/skills/orchestrate-feature/SKILL.md against authoring.md: 2 BLOCKING (rule 9), 0 SHOULD_FIX, 0 UNVERIFIED premises.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING F1, rule 9: protocol/orchestrator.md:461-462 orders "tell the human, set BLOCKED, stop"; new :444-446 orders ledger first, question last. See § F1.
  - BLOCKING F2, rule 9: grill-plan SKILL.md:70-71 says ask independent questions "now", beside lane-gap dispatches; new orchestrator.md:447-449 bans a question above a tool call. See § F2.
  - One clause in the new subsection can satisfy both: every other action of the stop (ledger writes, step 4 orders, reporting output) comes before the question. See § F1.

skill_calls:
  - none

risks:
  - plugin validate printed LICENSE_MISSING and ICON_MISSING directory notes for the plugin as a whole; outside scope, and they do not fail validation.

## Orchestrator brief
Verdict FAIL on two rule-9 findings, both in protocol/orchestrator.md (in scope), one fix each or one shared clause.
- § F1: readiness BLOCKED bullet orders the human message before the ledger write; the new rule orders the reverse.
- § F2: grill-plan § 3 "ask now" beside a foreground lane-gap dispatch puts the question above a tool call, which the new rule says is not a question.
- § Passed: what was judged and found consistent.

## F1

- **Rule:** authoring.md § "Two instructions may not disagree".
- **Where:** protocol/orchestrator.md:461-462 (§ 3 "Readiness is checked before the first build order", the "Anything else" bullet) against the new :442-446 (§ 3 "A stop ends with its question").
- **The disagreement:** the readiness bullet is an ordered sequence: "Tell the human what the command printed, set `status: BLOCKED` with `blocked_on:` naming the command, and stop." The new rule applies "at every stop, of any kind" and orders the opposite: "Make the stop's ledger writes first. Then end the turn with the question itself." A failed readiness check is a stop, and the two texts sit in the same section, so the orchestrator reads both and must pick one order; the readiness order puts the message to the human above the ledger edit — the case the new rule exists to prevent.
- **What would satisfy it:** reword the readiness bullet so the ledger write comes first and the turn ends with the question, e.g. "set `status: BLOCKED` with `blocked_on:` naming the command, then end the turn with what the command printed and the question (§ 'A stop ends with its question')". Or add one line to the new subsection saying it fixes the order for every stop procedure in this file. Either states which wins.

## F2

- **Rule:** authoring.md § "Two instructions may not disagree".
- **Where:** plugins/agentic-core/skills/grill-plan/SKILL.md:53-54 and :70-71 (§ 3) against the new protocol/orchestrator.md:447-449.
- **The disagreement:** at a grill stop, grill-plan § 3 has the orchestrator dispatch fact and lane-gap orders at the stop and says "Do not hold the whole round for these dispatches: ask the human the questions that do not depend on them now." With a foreground dispatch, "now" puts the questions above the dispatch's tool call. The new rule says a question "asked above a tool call, is not a question" and that the turn must end with the question. One reader, one situation, two orders: ask then dispatch (grill-plan) or dispatch then ask (new rule). Nothing says which wins.
- **What would satisfy it:** one clause in the new subsection, which is in scope: the orders step 4 permits at a stop are dispatched before the question, and "now" in a grill round means this turn's closing message. grill-plan is out of this order's scope, so the fix belongs in orchestrator.md unless a later order rewords grill-plan § 3.
- **Shared fix:** a single bullet in the new subsection — "Everything else the stop does — its ledger writes, the orders step 4 permits, reporting what a command printed — comes before the question" — resolves F1 and F2 together.

## Passed

- Rule 1 (layers): the rule sits in protocol/orchestrator.md, which only the dispatcher reads; it names no repo path, lane or trigger. The skill line is a step that cites it.
- Rule 2 (one home): no other protocol file states where the question goes at a stop (searched orchestrator.md, PROTOCOL.md, gates.md, authoring.md). The SKILL.md line at :177-178 compresses the rule to its two actions and cites the subsection by name; it adds no condition of its own.
- Rule 9, other text checked: orchestrator.md § 1 "The row is written when the head returns" (ledger before telling the human) agrees; § 3 step 4 and the budget-ceiling stop give no order and agree; § 5 decisions.md writes happen after the ruling and do not conflict; § 8 tracker stops give no order. grill-plan § 4: the question block plus the assumed list is the question, nothing in it forbids stating what each answer starts, and its decisions.md write follows the reply. orchestrate-feature § Human stops and § Degrading gracefully agree.
- Rule 8: the new bullets carry one fact each, under 200 characters, with a stated why and no provenance.
- Rules 3-7: no frontmatter, pack, index or command changed in this edit.
