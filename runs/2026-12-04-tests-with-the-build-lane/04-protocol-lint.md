REPORT 2026-12-04-tests-with-the-build-lane/04
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no frontmatter error (LICENSE/icon are directory checks only); 0 BLOCKING, 0 SHOULD_FIX; F1 closed; 0 UNVERIFIED new. Anchor: protocol/authoring.md. Scope: plugins/agentic-core/agents/engineer.md, plugins/agentic-core/agents/test-engineer.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/producer.md, plugins/agentic-core/agents/designer.md, protocol/orchestrator.md, protocol/authoring.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F1 closed: engineer.md:87-88 ends "whatever the design plan gave your lane" and :91 opens "On any other order", so the three bullets partition change request / no plan / plan giving none. see § Answers
  - Q (what tests an engineer owes, five cases): yes in all five, each resolved by one bullet with no second bullet directing otherwise. see § Answers
  - No new contradiction with PROTOCOL.md § 2 and § 5, engineer.md § Scope discipline and § Handling a change request, or orchestrator.md § 3 and § 6. see § Answers

skill_calls:
  - none

risks:
  - none

## Orchestrator brief
Verdict PASS. F1, open after slot 03, is closed by the two clauses the slot 03 finding named; no new finding.
- § Answers: F1 judgment with lines, the five-case question, and the unchanged text checked against the three bullets.
- § Checks passed: parser, and the rules the changed bullets could touch.

## Answers

1. **F1 — closed.** `plugins/agentic-core/agents/engineer.md:87-88`: "On a change request you owe the tests the request names, and no others, whatever the design plan gave your lane." `:89-90` and `:91-92` both open "On any other order". Each bullet now says which cases it covers (authoring.md § "Two instructions may not disagree", second bullet).
2. **Can an engineer reading only PROTOCOL.md and engineer.md tell what tests it owes?** Yes.
   - Targets named in the order: engineer.md:83, agreeing with PROTOCOL.md:128-129.
   - Change request naming a test, a plan giving its lane none in context: engineer.md:87-88 writes it; :91 no longer applies ("any other order").
   - Change request naming none: engineer.md:87 "and no others"; :89 and :91 excluded.
   - No design plan in inputs, not a change request: engineer.md:89-90 picks by the core's list; :110 names them in `handoff`, as PROTOCOL.md:129-130 asks.
   - A plan giving its lane no target, not a change request: engineer.md:91-92, owes none.
   - The non-CR branches are exhaustive with :83: plan absent (:89), plan present giving none (:91), plan present giving targets (:83).
3. **Against the unchanged text the order named.**
   - PROTOCOL.md § 2 "Test targets" (:128-130): agrees; the CR case is outside it and :87 settles it.
   - PROTOCOL.md § 5 (:394-396, "fixes exactly what it names"): agrees with :87 "and no others".
   - engineer.md § Scope discipline (:75-79): untouched by the three bullets; no conflict.
   - engineer.md § Handling a change request (:118-121): agrees with :87.
   - orchestrator.md § 3 (:557-571): a CR order carries the CR path in `inputs`, resumed or cold; :87 holds either way, independent of any plan in context.
   - orchestrator.md § 6 (:828-836): :830 "With no design plan, name none: the lane picks them" matches :89; :833-836 untouched by the change.

## Checks passed

- **Parse.** `claude plugin validate plugins/agentic-core` ends "Validation passed"; LICENSE and icon items are plugin-directory checks, not frontmatter.
- **Rule 8.** Each of the three bullets is under 200 characters and carries one fact.
- **Rules 1, 2, 7.** The changed bullets name no repo path, framework or command, restate no protocol rule, and instruct no tool.
- **Rest of the edit.** Judged in slots 01-03; the three bullets touch none of it except as checked above (test-engineer.md:40-42, tech-lead.md:65-66, :74-79, producer.md, designer.md, SKILL.md and orchestrator.md:833-836 do not refer to change requests or to a lane owing none).
