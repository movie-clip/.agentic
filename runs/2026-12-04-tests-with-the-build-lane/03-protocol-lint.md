REPORT 2026-12-04-tests-with-the-build-lane/03
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no frontmatter error (LICENSE/icon are directory checks only); 1 BLOCKING (rule 9), 0 SHOULD_FIX; F2 closed; 0 UNVERIFIED new. Anchor: protocol/authoring.md. Scope: plugins/agentic-core/agents/engineer.md, plugins/agentic-core/agents/test-engineer.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/producer.md, plugins/agentic-core/agents/designer.md, protocol/orchestrator.md, protocol/authoring.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING F1 (slots 01-02 F1, still open), rule 9: engineer.md:90 "With a design plan that gives your lane no test target, you owe none" does not exclude a change request, against :87 "you owe the tests the request names". see § Findings
  - F1 has had its two rounds (gates.md § 4); a third round is not dispatched (orchestrator.md § 3 step 3) and goes to the human. The fix is one clause, see § Findings.
  - F2 closed: engineer.md:98-100 states the not-meant-to-change case and :101-103 opens with its own condition, so each bullet says which cases it covers.
  - Q1 (what tests an engineer owes): no. Named, CR naming none, no plan, plan giving none: yes. CR naming a test fails at engineer.md:90 when a plan giving its lane none is in context (F1). see § Answers
  - Q2 (a test the change breaks): yes in all five cases, engineer.md:98-107. see § Answers

skill_calls:
  - none

risks:
  - none

## Orchestrator brief
Verdict FAIL on one finding, F1, now past its two rounds: one bullet in engineer.md § "Tests for what you build" lacks the scope its neighbour gives. F2 is closed.
- § Findings: F1 at engineer.md:90 against :87, with the one-clause fix.
- § Answers: the two questions the order's definition_of_done asks, case by case.
- § Checks passed: parser, model and effort, layers, one home, unchanged text searched for new contradictions.

## Findings

### F1 — BLOCKING — rule 9, authoring.md § "Two instructions may not disagree" ("A rule and its exception are one fact … fine only when each bullet still says which cases it covers")

Slot 02's F1 case (a change request reaching the picking bullet) is closed: engineer.md:88 now opens "On any other order". The fix left one bullet of the same three-way split unscoped; per gates.md § 4 that is F1 continued, not a new finding.

- **Where.** `plugins/agentic-core/agents/engineer.md:90`: "With a design plan that gives your lane no test target, you owe none."
- **Against.** `plugins/agentic-core/agents/engineer.md:87`: "On a change request you owe the tests the request names, and no others." Also `engineer.md:117` and `PROTOCOL.md:394` ("fixes exactly what it names").
- **The situation.** A run's design plan gives this lane no test target. The reviewer or a gate fails the lane's work and the change request names a test (e.g. one that fails on the bug). The lane is resumed with its original context (orchestrator.md:566-568 prefers that) or re-dispatched with the plan in `inputs` (engineer.md:66). :87 says write the test; :90 says it owes none. :88 excludes change requests by name; :90 does not.
- **Consequence.** An engineer that reads :90 as the rule for its run skips the test the request asked for; the gate re-runs and fails again, spending a round on an instruction conflict rather than on the work.
- **What would satisfy it.** Give :90 the same scope as :88, e.g. "On any other order, with a design plan that gives your lane no test target, you owe none." Equivalently, end :87 with "whatever the design plan gives your lane".

## Answers

1. **Can an engineer reading only PROTOCOL.md and engineer.md tell what tests it owes?** No.
   - Targets named in the order: yes, engineer.md:83, agreeing with PROTOCOL.md:128-129 and orchestrator.md:828-830.
   - A change request that names a test: yes at engineer.md:87 alone; fails at engineer.md:90 when a design plan giving its lane no target is in its context (F1).
   - A change request that names none: yes, engineer.md:87 "and no others"; :90 agrees where it applies.
   - No design plan in its inputs, not a change request: yes, engineer.md:88-89; names them in `handoff` (:108), as PROTOCOL.md:129-130 asks.
   - A design plan that gives its lane no target: yes, engineer.md:90.
2. **For a test its change breaks, can it tell what to do?** Yes.
   - In scope, behaviour not meant to change: engineer.md:98-100, fix the change, not the test.
   - In scope, meant to change, proving a test target: engineer.md:101-102, update it.
   - In scope, meant to change, proving something else: engineer.md:101-103, remove it and list it in `changed`, consistent with PROTOCOL.md § 3 "Removing and renaming files" (removal only inside `scope`, :98).
   - A guardrail test: a guardrail is a target (PROTOCOL.md:118) not meant to change (PROTOCOL.md:210-211, REFUSED if the order requires it), so :98-100 applies and :106 forbids removing or weakening it.
   - Outside scope: engineer.md:104-105, stop and report, citing § Scope discipline (:75); on a change request the fence is :118-119, consistent.
3. **Against the unchanged text the order named.**
   - PROTOCOL.md § 2 "Test targets" (:128-130): agrees; :87 sets the change-request case, which core § 2 does not address and core § 5 (:394) supports.
   - PROTOCOL.md § 5 (:376-378, :394-396): agrees with :87 and :104-105; disagreement handling is untouched.
   - engineer.md § Scope discipline (:75-79): agrees; :98 and :104 bound test work by `scope`.
   - engineer.md § Handling a change request (:116-127): agrees with :87; settling a test the fix itself broke (:98-103) is not adjacent work. The one disagreement is :90 (F1).
   - orchestrator.md § 3 (:432-583): no contradiction; CR orders carry the CR path in `inputs` (:564-565), and :87 does not depend on a plan being present.
   - orchestrator.md § 6 (:828-836): agrees; :830 "the lane picks them" matches :88, :833-834 matches :98.

## Checks passed

- **Parse.** `claude plugin validate plugins/agentic-core` ends "Validation passed"; the LICENSE and icon items are plugin-directory checks, not frontmatter.
- **Rules 3 and 4.** All ten agent files carry `model:` and `effort:` matching authoring.md's tables; no `inherit` or `fable`.
- **Rule 1.** The changed text names no repo path, framework or command; `<projectDir>/capabilities/testing.md` is the network's binding path, as at test-engineer.md:24.
- **Rule 2.** engineer.md:88 and :104-105 cite the core's list and § Scope discipline; no protocol file repeats the new rules.
- **Rule 7.** engineer.md:4 and test-engineer.md:4 hold the same `tools:`; nothing new instructs a tool either lacks.
- **Rule 8.** Every bullet in engineer.md:87-109 is under 200 characters.
- **Unchanged text searched.** "test lane", "test order", "tests-only", "implementation before", "test slice", "write them" across PROTOCOL.md, protocol/*.md, agents and skills: only docs-engineer.md:58, which still holds for the docs lane; test-engineer.md:40-42, tech-lead.md:65-66 and :78-79, producer.md:353-354, SKILL.md:130 and orchestrator.md:833-836 agree with each other.
