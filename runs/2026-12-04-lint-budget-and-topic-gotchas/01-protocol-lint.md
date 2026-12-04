REPORT 2026-12-04-lint-budget-and-topic-gotchas/01
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate: "Validation passed" (directory-profile LICENSE/icon notes only, not a failure). Linted protocol/authoring.md and plugins/agentic-core/agents/protocol-linter.md: 2 BLOCKING, 0 SHOULD_FIX. Anchor: orchestrator.md § 3, gates.md § 4, packs.md, check_report.py check_budget. 0 UNVERIFIED premises.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING F1 — rule 9 + Indexing rule 3, protocol/authoring.md:307-308: "a command the lane will run" is not "something the order states"; see § Findings
  - BLOCKING F2 — rule 9 (carve-out broader than its grant), plugins/agentic-core/agents/protocol-linter.md:55: check 6 drops the "bites only one kind of work" limit; see § Findings
  - DoD answer (1): a pack author reading only § Indexing can tell WHETHER a gotcha section may be conditional (yes), but not WHAT its row must say: no, because of protocol/authoring.md:308 (F1)
  - DoD answer (2): the `budget: 2` sentence (protocol/authoring.md:398-401) reads as a stated replacement of orchestrator.md § 3, not a contradiction; no finding
  - budget arithmetic checked: two gates.md § 4 rounds = 3 lint dispatches; at budget 2 the replan comes at spent 2 and the hard stop at 4, so both rounds fit
  - the exception paragraph agrees with rule 3 (line 290), the hazard paragraph above it and the procedures paragraph below it, and packs.md:60-61; only F1's item breaks it

skill_calls:
  - none

risks:
  - 1 of the 17 earlier lint runs (2026-12-04-tests-with-the-build-lane) used 4 lint dispatches, which still reaches the new hard stop of 4; rationale, not a finding
  - `claude plugin validate` reports LICENSE_MISSING for the plugin directory profile; outside scope, and it does not fail the validation

## Orchestrator brief

Verdict FAIL on two BLOCKING findings, both in the topic-gotcha exception (edit 1); the budget edit (edit 2) passes.
- § Findings — F1 (authoring.md:307-308) and F2 (protocol-linter.md:55): each with the rule, the line and what would satisfy it.
- § Budget — why `budget: 2` is a stated replacement and not a contradiction.

## Findings

### F1 — BLOCKING — `protocol/authoring.md` lines 305-310

Rule: `authoring.md` § "Indexing a pack or profile", rule 3 (line 290), and
§ "Two instructions may not disagree" (an exception may not be broader than the
section that grants it).

The governing clause says that the row names the work "by something the order
states". The third item in its list, "a command the lane will run", is not
something the order states. A lane often decides on a command only after it
starts work, for example a migration for an order that says "add a column". A
pack author who follows the list writes "your order runs a migration". The lane
reads its order, finds no migration in it, skips the section, and is bitten.
That is the cheap-direction mistake rule 3 exists to prevent. "a file type" has
the same weakness when `scope` names a directory and not a glob.

What would satisfy it: tie each item to an order field, e.g. "a path or glob in
`scope`, a file type a `scope` entry names, a command the order's
`verification` names". Dropping the command item also satisfies it.

### F2 — BLOCKING — `plugins/agentic-core/agents/protocol-linter.md` line 55

Rule: `authoring.md` § "Two instructions may not disagree" (an exception may not
be broader than the section that grants it). The linter reads both files.

The added sentence is "A row that names the work by what the order states is
evaluable". It grants the carve-out on how the row is worded alone. The
exception at `authoring.md`:305-310 has two conditions. The hazard must bite
only one kind of work, and the row must name that work. A hazard that bites
whatever the order touches "stays always-read" (line 309-310). Check 6 as
written would pass a gotcha that bites every order and sits in a topic section
whose row names a scope path. That is the risk the `los-tres` testing-pack split
carries.

What would satisfy it: name both conditions, e.g. "A hazard that bites only one
kind of work may be conditional when its row names that work by what the order
states (`authoring.md` § Indexing a pack or profile)".

## Budget

`protocol/authoring.md`:398-401 says "For such a run this replaces the budget
`orchestrator.md` § 3 derives". This is the resolution that § "Two instructions
may not disagree" accepts as valid: it states which instruction wins. It follows
the same pattern as step 3's existing "this step replaces `orchestrator.md`
§ 3's change-request routing". It does not contradict "Derive it, do not pad
it" (orchestrator.md:522). It replaces the derivation for one named class of
run, and it gives a reason the ledgers support: 13 of the 17 earlier lint runs
under `runs/` have two or more `protocol-lint` artifacts (counted).

It does not contradict the hard stop (orchestrator.md:540) either. Twice the
original is now 4. `gates.md` § 4 allows two rounds, which take three lint
dispatches. `check_report.py` `check_budget` does not derive a budget from
`## Phases`, so `budget: 2` passes mechanically.
