# RUN 2026-12-08-pack-correction-routing
request:      Lint one text change (v0.10.29): protocol/packs.md § Applying corrections gains one bullet that routes a new fact to the topic section whose index row fits. Audit the los-tres frontend pack, whose always-read Layout and Next.js sections were split into topic sections by moving paragraphs.
agentic_root: C:\projects\investments\.agentic
network:      0.10.29
project:      none
story:        NONE
status:       CLOSED
phase:        close
plan:         v2
budget:       3 — protocol-lint 1, re-lint 2 (v2 +1: the pack audit raised new findings on the first re-lint)
intake:       2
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

## Closed
| kind | from | absorbed by | one-line |
|---|---|---|---|

## Rounds
| finding | lane | round | of | caused by |
|---|---|---|---|---|

## Replans
| plan | because | change |
|---|---|---|
| v2 | 02-protocol-lint found F1-F14 fixed and raised four new rule-6 findings (F15-F18) in the pack that 01 had missed: one more re-lint | verify +1 (03 re-lint); budget 2 → 3 |
