REPORT 2026-12-04-tests-with-the-build-lane/02
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no frontmatter error (LICENSE/icon are directory checks only); 2 BLOCKING (rule 9), 0 SHOULD_FIX; 3 UNVERIFIED. Anchor: protocol/authoring.md. Scope: plugins/agentic-core/agents/engineer.md, plugins/agentic-core/agents/test-engineer.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/producer.md, plugins/agentic-core/agents/designer.md, protocol/orchestrator.md, protocol/authoring.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING F1 (slot 01 F1, still open for one case), rule 9: engineer.md:87-88 tells a change-request order with no plan in inputs to pick targets; engineer.md:112-115 and PROTOCOL.md:128-130 say otherwise. see § Findings
  - BLOCKING F2 (slot 01 F2, renumbered: caused by its fix), rule 9: engineer.md:98-99 says update or remove a broken test without saying it covers only behaviour meant to change (engineer.md:96-97). see § Findings
  - Both continue slot 01's findings per gates.md § 4: the next fix is round 2 of 2; a third round on either goes to the human.
  - Q1 (what tests an engineer owes): no. Named targets yes (:83); no plan yes (:87); plan giving none yes (:88); change request fails at engineer.md:87-88 (F1). see § Answers
  - Q2 (a broken test): no. Outside scope yes (:100-101); guardrail yes (:96-97, :102); in scope, target or other, fails at engineer.md:98-99 (F2). see § Answers
  - Slot 01 risks 1, 4 and 5 are closed by the edit: engineer.md:102 uses the core's term, :94 carries <projectDir>/, :96-97 names the wrong-change case.

skill_calls:
  - none

risks:
  - UNVERIFIED: engineer.md:94 assumes every project with a build lane has <projectDir>/capabilities/testing.md; not opened in any bound repo this round.
  - UNVERIFIED: engineer.md:102 assumes each profile numbers its guardrails, as core § 2 and § 3 do; no profile opened this round.
  - UNVERIFIED, pack out of scope: slot 01 found portfolio testing.md:159-161 instructs probe_engine/build_snapshot, which engineer.md:60-62 forbids a frontend order that :94 now sends there. Not re-opened.

## Orchestrator brief
Verdict FAIL: both slot 01 findings are narrowed but each leaves one case open, both in engineer.md § "Tests for what you build"; each fix is one clause.
- § Findings: F1 (engineer.md:87-88, change-request case) and F2 (engineer.md:98-99, rule split from its exception), each with what would satisfy it.
- § Answers: the two questions the order's definition_of_done asks, case by case.
- § Checks passed: parser, model and effort, layers, one home, the unchanged text searched for new contradictions.

## Findings

### F1 — BLOCKING — rule 9, authoring.md § "Two instructions may not disagree"

Slot 01 F1, closed for the case of a design plan giving this lane no targets (engineer.md:88), still open for the change-request case slot 01 F1 also named.

- **Where.** `plugins/agentic-core/agents/engineer.md:87-88`: "With no design plan in your `inputs`, you pick the test targets by the core's list."
- **Against.**
  - `plugins/agentic-core/agents/engineer.md:112-115`: on a change request, "fix **exactly** what it names. Nothing adjacent. Its `scope fence:` line is the boundary".
  - `PROTOCOL.md:128-130`: the lane picks targets only "With no design plan" for the run; with one, the order names what the lane owes.
  - `protocol/orchestrator.md:564`: a change-request order carries "the CR path in `inputs`" — nothing requires the design plan there.
- **The situation.** A gate fails in a run that has a design plan; the orchestrator dispatches the engineer with the CR path and the `raised by` report in `inputs`, no plan. The condition at :87 is met, so the engineer picks targets by the core's list and writes tests for them. Core says it owes none beyond what the order names; § Handling a change request says nothing adjacent. Picked tests outside the fence then stop the order (§ Scope discipline).
- **Consequence.** An engineer either adds unrequested tests (which tech-lead.md:144-145 then asks to remove) or stops on a fence the fix never needed; nothing records which reading it took.
- **What would satisfy it.** State the change-request case, in § Tests or § Handling a change request: e.g. "On a change request you owe the tests the request names, and no others." Either location is fine; the picking bullet must no longer reach a change-request order.

### F2 — BLOCKING — rule 9, authoring.md § "Two instructions may not disagree" ("A rule and its exception are one fact … fine only when each bullet still says which cases it covers")

Slot 01 F2 is closed for the scope question (engineer.md:96, :100-101 now bound the rule to `scope` and send outside work to § Scope discipline). The fix split a new exception from the rule it limits; per gates.md § 4 that is F2 renumbered, not a new finding.

- **Where.** `plugins/agentic-core/agents/engineer.md:98-99`: "Update a broken test that proves a test target; remove one that proves anything else, and list the removal in `changed`."
- **Against.** `plugins/agentic-core/agents/engineer.md:96-97`: "If the behaviour it proves was not meant to change, your change is wrong."
- **The situation.** In scope, a test breaks on behaviour the change was not meant to alter. :97 says fix the change and keep the test; :98-99 says update it (a target) or remove it (anything else), and does not say it covers only behaviour that was meant to change.
- **Consequence.** The engineer removes or rewrites the one test that caught its own regression, and the report lists the removal as compliant; no later gate sees the lost signal.
- **What would satisfy it.** Make :98-99 name its case: e.g. "When the behaviour was meant to change, update a broken test that proves a test target; remove one that proves anything else …". Merging :96-99 into one bullet also satisfies it.

## Answers

1. **Can an engineer reading only PROTOCOL.md and engineer.md tell what tests it owes?** No.
   - Targets named in the order: yes, engineer.md:83, agreeing with PROTOCOL.md:128-129 and orchestrator.md:828-830.
   - No design plan in its inputs: yes, engineer.md:87-88 picks by the core's list; :104-105 names them in `handoff`, as PROTOCOL.md:130 asks.
   - A design plan giving its lane no target: yes, engineer.md:88 "you owe none" — slot 01 F1's main case is closed.
   - A change request: fails at engineer.md:87-88 (F1).
2. **For a test its change breaks, can it tell what to do?** No.
   - In scope, proving a test target: fails at engineer.md:98-99 when the behaviour was not meant to change (F2); clear when it was.
   - In scope, proving something else: fails at engineer.md:98-99 the same way (F2): remove, or fix the change per :97.
   - In scope, proving a guardrail: yes. A guardrail is a target (PROTOCOL.md:118) not meant to change (PROTOCOL.md:210-211), so :97 says the change is wrong, and :102 forbids removing or weakening the test whatever :98 says.
   - Outside scope: yes, engineer.md:100-101, citing § Scope discipline (:75); consistent with § Handling a change request (:114-115).
3. **Against the unchanged text the order named.**
   - PROTOCOL.md § 2 "Test targets" (:128-130): agrees on the no-plan and plan-gives-none cases; diverges on the change-request case (F1).
   - PROTOCOL.md § 3 "Removing and renaming files" (:221-233): agrees; removal is now bounded to `scope` (:96) and listed in `changed` (:99).
   - engineer.md § Scope discipline (:75): agrees; :100-101 defers to it.
   - engineer.md § Handling a change request (:112-115): agrees on broken tests; disagrees with :87-88 on picking targets (F1).
   - orchestrator.md § 6 (:828-836): agrees; :830 "the lane picks them" and :833-834 scope covering test paths match engineer.md:87 and :96.

## Checks passed

- **Parse.** `claude plugin validate plugins/agentic-core` exits 0, "Validation passed"; the LICENSE and icon items are plugin-directory checks, not frontmatter.
- **Rules 3 and 4.** All ten agent files carry `model:` and `effort:`; each matches its row at authoring.md:132-134 and :158-159. No `inherit` or `fable`.
- **Rule 1.** The fixed text names no repo path, framework or command; `<projectDir>/capabilities/testing.md` is the network's binding path, as at test-engineer.md:24.
- **Rule 2.** engineer.md:87 and :100-101 cite the core's list and § Scope discipline rather than restating them; no protocol file repeats the new rules.
- **Rule 7.** engineer.md:4 holds the same `tools:` as test-engineer.md:4, so the testing pack's commands are runnable, save the frontend ban already in `risks`.
- **Rule 8.** Every new bullet in engineer.md:87-105 is under 200 characters.
- **Unchanged text searched.** "different lane", "test lane", "test slice", "implementation before tests" across PROTOCOL.md, protocol/*.md, agents and skills: only docs-engineer.md:58, which still holds for the docs lane.
