# RUN 2026-12-04-test-targets
request:      Lint the admission rule for tests (v0.10.21): tests are owed for test targets, not for every acceptance criterion. The definition and the list are in PROTOCOL.md § 2 "Test targets"; the story's test plan names them (plugins/agentic-core/agents/producer.md § "Test plan"); the tech lead's design plan lists them and its integration review judges them (plugins/agentic-core/agents/tech-lead.md); the acceptance review checks them (plugins/agentic-core/agents/reviewer.md); the test lane covers them and nothing else (plugins/agentic-core/agents/test-engineer.md); an order names them (protocol/orchestrator.md § 6); the build go shows them (plugins/agentic-core/skills/orchestrate-feature/SKILL.md).
agentic_root: C:\projects\investments\.agentic
network:      0.10.21
project:      none
story:        NONE
status:       CLOSED
phase:        close
plan:         v3
budget:       4 — protocol-lint 1, re-lints 3 (ruling D-1 on the budget)
intake:       1
spent:        3
next:         none — CLOSED
gates:        protocol-lint PASS (03)

## Phases
| phase | lane | fires when | state |
|---|---|---|---|
| verify | protocol-lint | always — the run exists to lint a network edit | satisfied — 03 |

## Artifacts
| # | lane | mode | agent | model | artifact | status | verdict |
|---|------|------|-------|-------|----------|--------|---------|
| 01 | protocol-lint | — | protocol-linter | opus | 01-protocol-lint.md | DONE | FAIL |
| 02 | protocol-lint | — | protocol-linter | opus | 02-protocol-lint.md | DONE | FAIL |
| 03 | protocol-lint | — | protocol-linter | opus | 03-protocol-lint.md | DONE | PASS |

## Open
| kind | from | ref | one-line | state |
|---|---|---|---|---|

## Replans
| plan | because | change |
|---|---|---|
| v2 | 01-protocol-lint FAIL: tech-lead.md Mode B item 6 said the existence of tests is not checked and then blocked on a missing one; reviewer.md item 2 took the owed targets from the story plan while core § 2 takes them from the design plan or the lane | item 6 leads with both checks and names the source of the targets with and without a plan; reviewer item 2 uses the same two sources; orchestrator.md § 6 gives a gate that source as an input; one re-lint added; budget 1 → 2 |
| v3 | 02-protocol-lint FAIL: the sentence "a criterion that itself asks for a test is a test target" in tech-lead.md contradicted the core list (F3) and left the reviewer two answers for such a criterion (F4) | the case is stated once, in PROTOCOL.md § 2, as one of two cases that win over the exclusion; the tech-lead sentence is gone; reviewer description and "the design plan" reworded; by the owner's ruling D-1, budget 2 → 4 |
