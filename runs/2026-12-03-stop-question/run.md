# RUN 2026-12-03-stop-question
request:      Lint the stop-question rule: the new subsection "A stop ends with its question" in protocol/orchestrator.md § 3 and the line that cites it in plugins/agentic-core/skills/orchestrate-feature/SKILL.md § Human stops.
agentic_root: C:\projects\investments\.agentic
network:      0.10.12
project:      none
story:        NONE
status:       CLOSED
phase:        close
plan:         v2
budget:       2 — protocol-lint 1, re-lint after F1 and F2 1
intake:       1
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
| should_fix | 02-protocol-lint | protocol/orchestrator.md:446 | second bullet of the new subsection is 225 chars (limit 200); shortened with the v0.10.13 edit to the same file | CARRIED |

## Replans
| plan | because | change |
|---|---|---|
| v2 | 01-protocol-lint FAIL: F1 readiness bullet order, F2 grill-plan orders at the stop | both fixed in orchestrator.md § 3; one re-lint added; budget 1 → 2 |
