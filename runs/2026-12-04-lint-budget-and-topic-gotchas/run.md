# RUN 2026-12-04-lint-budget-and-topic-gotchas
request:      Lint two text changes (v0.10.23). (1) protocol/authoring.md § "Indexing a pack or profile": a hazard that bites only one kind of work may sit in a conditional section whose row names the work by something the order states; plugins/agentic-core/agents/protocol-linter.md check 6 points at it. (2) protocol/authoring.md § "Linting a network edit" step 1: a lint run in `<agenticRoot>/runs/` is budgeted at 2, the lint and one re-lint (TD-33).
agentic_root: C:\projects\investments\.agentic
network:      0.10.23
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

## Replans
| plan | because | change |
|---|---|---|
