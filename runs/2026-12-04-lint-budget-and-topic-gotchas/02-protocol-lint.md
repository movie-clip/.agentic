REPORT 2026-12-04-lint-budget-and-topic-gotchas/02
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate: "Validation passed" (directory-profile LICENSE/icon notes only). Re-linted protocol/authoring.md and plugins/agentic-core/agents/protocol-linter.md: F1 closed, F2 closed, 0 BLOCKING, 0 SHOULD_FIX. Anchor: slot 01 findings, PROTOCOL.md § 1 steps 4-5 and work-order fields, packs.md. 0 UNVERIFIED premises.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F1 closed: protocol/authoring.md:306-308 ties all three items to order fields (`scope`, a `scope` entry, `verification`); see § F1
  - F2 closed: plugins/agentic-core/agents/protocol-linter.md:55 now names both conditions of the exception; see § F2
  - DoD answer: yes, a pack author reading only § Indexing can tell whether a gotcha section may be conditional and what its row must say (authoring.md:301-311)
  - no new contradiction with rule 3 (authoring.md:290-292), the paragraphs at 301-303 and 313-317, or packs.md:54-62
  - the `budget: 2` sentence (authoring.md:399-402) is untouched by either fix; slot 01's judgment stands

skill_calls:
  - none

risks:
  - `claude plugin validate` reports LICENSE_MISSING under the directory profile; outside scope, and it does not fail the validation

## Orchestrator brief

Verdict PASS: both findings slot 01 left open are closed, and the fixes add no new contradiction.
- § F1 — the three order-stated items, checked against the work-order fields in PROTOCOL.md.
- § F2 — check 6 against the exception it points at.
- § Pack author test — the yes answer, with the lines that carry it.

## F1 — closed — `protocol/authoring.md` lines 305-311

The list now reads "a path or glob in `scope`, a file type a `scope` entry
names, a command the order's `verification` names" (lines 306-308). Each item
is a field of the work order (PROTOCOL.md § 3: `scope:` line 83,
`verification:` line 95). A lane can check each one at bind time (PROTOCOL.md
§ 1 steps 4-5, "any section your order touches"), before it starts work. The
case slot 01 described can no longer be written as a valid row: a migration the
lane chooses after it starts appears in no order field. This is the exact
wording slot 01 said would satisfy F1.

Against rule 3 (line 290): the exception permits a conditional section only
when the lane can evaluate its row before reading it, so it narrows rule 3 and
does not override it. Against lines 301-303: the hazard paragraph now ends
"with one exception", so the rule and its exception are one fact, as § "Two
instructions may not disagree" requires. Against lines 313-317: "When you
cannot tell which one a section is, it is always-read" still covers a section
that does not clearly meet the exception. Against packs.md:54-62: packs.md says
only findability and one-fact-one-section and does not speak to always-read, so
there is nothing to contradict.

## F2 — closed — `plugins/agentic-core/agents/protocol-linter.md` line 55

Check 6 now reads "A section whose hazards bite only one kind of work, with a
row that names that work by what the order states, is evaluable". It states
both conditions of authoring.md:305-307 and cites the section. It does not
grant the carve-out to a section that holds a hazard that bites whatever the
order touches: "whose hazards bite only one kind of work" excludes such a
section, which agrees with line 310-311 ("stays always-read"). "By what the
order states" points at the section, and the section lists the three fields, so
the checklist and the rule cannot disagree.

## Pack author test

Yes. A pack author who reads only § Indexing a pack or profile learns three
things. A gotcha section is always-read by default (lines 301-303). It may be
conditional only if every hazard in it bites one kind of work (line 305). Its
row must name that work by a `scope` path or glob, a file type a `scope` entry
names, or a command `verification` names (lines 306-308). The example row
(lines 308-310) shows the shape, and line 310-311 closes the general case.
