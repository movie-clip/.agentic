REPORT 2026-12-04-tests-with-the-build-lane/01
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no frontmatter error (LICENSE/icon are directory checks only); 2 BLOCKING (rule 9), 0 SHOULD_FIX; 2 UNVERIFIED. Anchor: protocol/authoring.md. Scope: plugins/agentic-core/agents/engineer.md, plugins/agentic-core/agents/test-engineer.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/producer.md, plugins/agentic-core/agents/designer.md, protocol/orchestrator.md, protocol/authoring.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING F1, rule 9 (Two instructions may not disagree): engineer.md:83-84 "With none named, you pick them" vs PROTOCOL.md:128-130, which lets a lane pick only with no design plan. see § Findings
  - BLOCKING F2, rule 9: engineer.md:94-95 makes any broken test "yours to settle", incl. removal; engineer.md:75, :108-109 and PROTOCOL.md § 3 stop work outside scope. see § Findings
  - Q engineer (which tests, order, runs, broken tests): no; fails at engineer.md:83-84 (F1) and engineer.md:94-95 (F2). see § Answers
  - Q broken-test bullet vs core § 3, Scope discipline, change request, gates.md § 3: yes for the first three (F2); no for gates.md § 3. see § Answers
  - Q orchestrator (test order vs tests in a build order): yes, orchestrator.md:833-836 with SKILL.md:130-131 and tech-lead.md:78-79. see § Answers
  - Q test-engineer still claims sole ownership of test files or a separate test order: no. see § Answers
  - Q engineer.md names a repo path, framework or command: no. see § Answers

skill_calls:
  - none

risks:
  - UNVERIFIED: engineer.md:96 relies on "a test the testing pack lists as a guardrail test"; grep finds that phrase in the los-tres packs only, not in budget, portfolio or tradingview testing.md.
  - UNVERIFIED: engineer.md:92 assumes every project with a build lane has capabilities/testing.md; confirmed by listing for six bound repos, not for any other.
  - Pack, out of scope: portfolio testing.md:159-161 instructs probe_engine/build_snapshot; engineer.md:92 now sends a frontend engineer there, and engineer.md:60-62 forbids both (authoring.md:322-325).
  - engineer.md:92 writes `capabilities/testing.md` without `<projectDir>/`, unlike engineer.md:25 and test-engineer.md:24; resolved against cwd it misses. No rule I can cite.
  - engineer.md:94-95 "Update one that proves a test target" does not name the case where the test is right and the change is wrong; a design question, not one rule 9 reaches.

## Orchestrator brief
Verdict FAIL on two rule-9 contradictions, both in engineer.md § "Tests for what you build"; each fix is one sentence.
- § Findings: F1 (engineer.md:83-84) and F2 (engineer.md:94-95), each with what would satisfy it.
- § Answers: the six questions the order's definition_of_done asks.
- § Checks passed: layer placement, one home, model and effort tables, bullet style, the unchanged text searched.

## Findings

### F1 — BLOCKING — rule 9, authoring.md § "Two instructions may not disagree"

- **Where.** `plugins/agentic-core/agents/engineer.md:83-84`: "You write the tests of the test targets your order names (core § 2). With none named, you pick them by the core's list."
- **Against.** `PROTOCOL.md:128-130`: "The design plan lists a run's test targets, and an order names the ones its lane owes in `definition_of_done`. With no design plan, the lane that owes tests picks them by this list." And `protocol/orchestrator.md:828-830`: an order that owes tests names its targets; "With no design plan, name none: the lane picks them."
- **The situation where they disagree.** A run with a design plan whose `test_targets` give this engineer's lane none (e.g. every target goes to the backend, and this is the frontend order), or a change-request order. The order names no targets. Core says the lane owes none; engineer.md says pick them by the list. An engineer reading both chooses, and Mode B item 6 (tech-lead.md:144-145) then files a `SHOULD_FIX` to remove what it picked.
- **What would satisfy it.** Condition the second sentence on the design plan, as core does: e.g. "With no design plan in your `inputs`, you pick them by the core's list and name them in `handoff`; with one that names none for your lane, you owe none."

### F2 — BLOCKING — rule 9, authoring.md § "Two instructions may not disagree" (a rule split from its exception; an exception broader than its section)

- **Where.** `plugins/agentic-core/agents/engineer.md:94-95`: "A test your change breaks is yours to settle. Update one that proves a test target. Remove one that proves anything else, and list it in `changed`."
- **Against.**
  - `engineer.md:75`: "The order's `scope` is a fence. Work outside it stops and reports."
  - `engineer.md:108-109`: under a change request, "the files it names are the only ones this order may change."
  - `PROTOCOL.md` § 3 "Removing and renaming files": "Remove or rename a repo file only where your order's `scope` covers the path and the work needs it."
- **The situation where they disagree.** The change breaks a test in a file the order's `scope` (or a request's `scope fence`) does not cover. `protocol/orchestrator.md:833-834` puts only "the test paths" of the tests tied to the change in scope, so a test elsewhere that the change happens to break is outside it. The bullet says settle it (edit or remove it); the fence says stop and report. Nothing says which wins.
- **What would satisfy it.** Bound the bullet to scope and say what happens outside it: e.g. "A test inside your `scope` that your change breaks is yours to settle: … A broken test outside it you do not touch: report it, per § Scope discipline." Either sentence ordering is fine; the bullet must name both cases.

## Answers

1. **Can an engineer reading only PROTOCOL.md and engineer.md tell which tests it writes, in what order, what it runs, and what it may do with a test its change breaks?** No.
   - Which tests, order with targets: yes, engineer.md:83.
   - Which tests, order with none: fails at engineer.md:83-84 (F1).
   - Order against the code: yes, engineer.md:87-89, one target at a time.
   - What it runs while building: yes, engineer.md:90-91.
   - Broken tests: fails at engineer.md:94-95 (F2), when the test lies outside `scope`. Inside it the bullet is clear.
2. **Does engineer.md:94-95 contradict PROTOCOL.md § 3 "Removing and renaming files", Scope discipline, Handling a change request, or gates.md § 3?**
   - PROTOCOL.md § 3: yes. It requires `scope` to cover a removed path; the bullet does not (F2). Listing in `changed` agrees.
   - Scope discipline (engineer.md:75): yes (F2).
   - Handling a change request (engineer.md:108-109): yes (F2).
   - gates.md § 3: no. That section forbids bypassing or weakening the runner, hook or CI; removing a non-target test changes what the suite holds, which core § 2 sanctions (tests are owed for targets only). engineer.md:96-97 protects guardrail tests, and the engineer does not read gates.md.
3. **Can an orchestrator reading only orchestrator.md and the skill tell when it dispatches a `test` order and when tests go in a build order?** Yes. orchestrator.md:833-834 puts a test tied to a source change in that lane's order; :835-836 lists what a `test` order is for; SKILL.md:130-131 sequences a `test` order after the code it tests. The plan's lane per target (tech-lead.md:78-79, :98) makes the split readable from the plan.
4. **Does test-engineer.md still claim to be the only lane editing test files, or that a feature's tests come to it as a separate order?** No. The description (test-engineer.md:3) now says the opposite. test-engineer.md:38 limits its own edits to test files in scope; it claims no exclusivity. test-engineer.md:40-42 agrees with orchestrator.md:833-836.
5. **Does engineer.md name a path, framework or command from a specific repo?** No. `capabilities/testing.md` (engineer.md:92) is the network's name for the test lane's pack, the same one test-engineer.md:24 binds to. The new section names no framework or command.

## Checks passed

- **Rule 1, four-layer split.** No repo path, framework or command in the changed agent text. The `test`-order rule sits in orchestrator.md (dispatcher-only); the skill line is sequence only.
- **Rule 2, one rule, one home.** No shape restated. The tests-only list in orchestrator.md:835-836 is a dispatch rule; engineer.md:101-102, tech-lead.md:65-66 and test-engineer.md:40-42 each state their own lane's boundary. No protocol file repeats it.
- **Rules 3 and 4, model and effort.** All ten agent files carry `model:` and `effort:`. engineer opus/medium, test-engineer sonnet/high, tech-lead opus/medium, producer sonnet/high, designer sonnet/high: each matches its rows at authoring.md:132-134 and :158-159. No `inherit` or `fable`. The changed cell at authoring.md:158 changes only the reason.
- **Rule 7, tool premises.** engineer.md:4 holds the same `tools:` as test-engineer.md:4, so the testing pack's commands are runnable by the engineer. The one exception is the frontend tool ban, filed under `risks` because the pack is out of scope.
- **Rule 8, bullet style.** Every new bullet is under 200 characters; a rule and its two cases (engineer.md:94-95) count as one fact.
- **Unchanged text searched.** The order's terms, searched across PROTOCOL.md, protocol/*.md, all agents and skills. docs-engineer.md:58 "Tests are a different lane" still holds for the docs lane. producer.md:356-357 forbids a ticket that has an agent gate itself; that concerns gates, not tests. reviewer.md:47-52 and tech-lead.md:136-145 read targets from the plan or `handoff`, unchanged and consistent.
