# RUN 2026-12-22-doubt-defaults-as-tests
request:      Lint one text change (v0.10.38): three "when unsure" defaults in two skills become tests the orchestrator can check. orchestrate-feature Intake step 5: a `not triggered` verdict names the fact that makes its clause false, and a row with no such fact is `pending` (was: "if you find yourself arguing with a clause, it fired"). Its framing note drops "if you are unsure whether framing fires, it fires", which step 5 now covers. grill-plan § 2: a node reaches the assumed list only when every test in its row holds, and one that fails a test and fits no other row is a human decision (was: "when you are unsure ... it is a human decision"). Each default keeps its direction. Finding 5 of the prompt audit of 2026-12-22.
agentic_root: C:\projects\investments\.agentic
network:      0.10.38
project:      none
story:        NONE
status:       CLOSED
phase:        close
plan:         v1
budget:       2 — protocol-lint 1, re-lint 1 (authoring.md § Linting a network edit, step 1)
intake:       2
spent:        2
next:         none — CLOSED
gates:        protocol-lint PASS (02)

## Phases
| phase | lane | fires when | state |
|---|---|---|---|
| verify | protocol-lint | always — the run exists to lint a network edit | satisfied — 02 |

## Artifacts
| # | lane | mode | agent | model | artifact | status | verdict |
|---|------|------|-------|-------|----------|--------|---------|
| 01 | protocol-lint | — | protocol-linter | opus | 01-protocol-lint.md | DONE | FAIL |
| 02 | protocol-lint | — | protocol-linter | opus | 02-protocol-lint.md | DONE | PASS |

## Open
| kind | from | ref | one-line | state |
|---|---|---|---|---|

## Closed
| kind | from | absorbed by | one-line |
|---|---|---|---|

## Rounds
| finding | lane | round | of | caused by |
|---|---|---|---|---|
| 01 F1: grill-plan § 2 names no winner for a node that fits the human-decision row and another row | protocol-lint | 1 | 2 | — |

## Replans
| plan | because | change |
|---|---|---|
