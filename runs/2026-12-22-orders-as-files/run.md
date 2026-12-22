# RUN 2026-12-22-orders-as-files
request:      Lint one text change (v0.10.33): a work order is a file, `<run_dir>/<nn>-order.md`, and the dispatch names its path. Two bullets added to protocol/orchestrator.md § 6, and the order files and `00-requirement.md` added to the list of what the main session writes in § 7.
agentic_root: C:\projects\investments\.agentic
network:      0.10.33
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
| 01 Finding 1: the § 7 list omits `tracker.md` | protocol-lint | 1 | 2 | — |

## Replans
| plan | because | change |
|---|---|---|
