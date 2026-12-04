# RUN 2026-12-04-tests-with-the-build-lane
request:      Lint the edit that moves test writing to the build lanes (v0.10.22): a build lane writes the tests of its test targets, before the code; the test lane does tests-only work. The rule is in plugins/agentic-core/agents/engineer.md § "Tests for what you build"; the test lane's narrowed job in plugins/agentic-core/agents/test-engineer.md (description and § "Scope discipline"); the lane of each test target in plugins/agentic-core/agents/tech-lead.md (Mode A items 3 and 7, the TECHNICAL PLAN block); the ticket rule in plugins/agentic-core/agents/producer.md § "Tickets"; one line in plugins/agentic-core/agents/designer.md; the dispatch rules in protocol/orchestrator.md § 6; one effort-table cell in protocol/authoring.md; the build-order line in plugins/agentic-core/skills/orchestrate-feature/SKILL.md.
agentic_root: C:\projects\investments\.agentic
network:      0.10.22
project:      none
story:        NONE
status:       CLOSED
phase:        close
plan:         v4
budget:       4 — protocol-lint 1, re-lints 3 (ruling D-1 on the budget)
intake:       1
spent:        4
next:         none — CLOSED
gates:        protocol-lint PASS (04)

## Phases
| phase | lane | fires when | state |
|---|---|---|---|
| verify | protocol-lint | always — the run exists to lint a network edit | satisfied — 04 |

## Artifacts
| # | lane | mode | agent | model | artifact | status | verdict |
|---|------|------|-------|-------|----------|--------|---------|
| 01 | protocol-lint | — | protocol-linter | opus | 01-protocol-lint.md | DONE | FAIL |
| 02 | protocol-lint | — | protocol-linter | opus | 02-protocol-lint.md | DONE | FAIL |
| 03 | protocol-lint | — | protocol-linter | opus | 03-protocol-lint.md | DONE | FAIL |
| 04 | protocol-lint | — | protocol-linter | opus | 04-protocol-lint.md | DONE | PASS |

## Open
| kind | from | ref | one-line | state |
|---|---|---|---|---|

## Replans
| plan | because | change |
|---|---|---|
| v2 | 01-protocol-lint FAIL: engineer.md told the lane to pick test targets whenever its order named none, while core § 2 lets a lane pick only with no design plan (F1); and it made any broken test the lane's to settle, against the scope fence (F2) | the pick depends on a design plan being in the inputs; a broken test is settled only inside `scope`, and one outside it is reported; guardrail tests named by the core's term; the pack path carries `<projectDir>`; one re-lint added, budget 1 → 2 |
| v3 | 02-protocol-lint FAIL: F1 stayed open for a change request, whose inputs carry no design plan; F2's fix split the update-or-remove rule from its condition | a change request owes only the tests it names; update or remove applies only when the behaviour was meant to change; by the owner's ruling D-1, budget 2 → 3 |
| v4 | 03-protocol-lint FAIL: F2 closed; F1 open on one clause, the design-plan bullet did not exclude a change request | both bullets for an order that is not a change request now say so, and the change-request bullet says it holds whatever the design plan gave the lane; by the owner's ruling D-1, budget 3 → 4 |
