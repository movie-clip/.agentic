# RUN 2026-12-03-parallel-runs
request:      Lint the parallel-runs rule: new paragraphs in protocol/orchestrator.md § 8 (one checkout per building run, branch from the remote default branch, take the default branch before close) and the three Tracker rows in plugins/agentic-core/skills/orchestrate-feature/SKILL.md that cite them.
agentic_root: C:\projects\investments\.agentic
network:      0.10.11
project:      none
story:        NONE
status:       CLOSED
phase:        close
plan:         v2
budget:       3 — protocol-lint 1, re-lint after F1-F4 1, re-lint after the skill row wording 1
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
| 02 | protocol-lint | — | protocol-linter | opus | 02-protocol-lint.md | DONE | PASS |
| 03 | protocol-lint | — | protocol-linter | opus | 03-protocol-lint.md | DONE | PASS |

## Replans
| plan | because | change |
|---|---|---|
| v2 | 02-protocol-lint PASS carried a wording note on the skill's merge row; the fix changes a linted file, so it owes a lint of its own | one re-lint added; budget 2 → 3 |
