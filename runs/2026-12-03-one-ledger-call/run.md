# RUN 2026-12-03-one-ledger-call
request:      Lint the one-ledger-call rule (v0.10.17): the paragraph "One call per head, not two" in protocol/orchestrator.md § 1, the resume sentence added in § 3 "A resumed session is the same session, or the ledger failed", and the "After each head" checklist and bullet in plugins/agentic-core/skills/orchestrate-feature/SKILL.md.
agentic_root: C:\projects\investments\.agentic
network:      0.10.17
project:      none
story:        NONE
status:       CLOSED
phase:        close
plan:         v2
budget:       2 — protocol-lint 1, re-lint after F1 to F5 1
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

## Replans
| plan | because | change |
|---|---|---|
| v2 | 01-protocol-lint FAIL: F1 to F5, the new order (route, then one call) contradicted § 1 "the row is written before you read the artifact" and steps 5 and 7 of the loop | the rule is narrowed: the row still goes first, and what the hand-back already settles rides in that same call; one re-lint added; budget 1 → 2 |
