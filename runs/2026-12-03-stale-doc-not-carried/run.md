# RUN 2026-12-03-stale-doc-not-carried
request:      Lint the stale-doc rule (v0.10.14): the paragraph "A stale doc is not carried" in protocol/orchestrator.md § 1 and the close checklist line that cites it in plugins/agentic-core/skills/orchestrate-feature/SKILL.md.
agentic_root: C:\projects\investments\.agentic
network:      0.10.14
project:      none
story:        NONE
status:       CLOSED
phase:        close
plan:         v1
budget:       1 — protocol-lint 1
intake:       1
spent:        1
next:         none — CLOSED
gates:        protocol-lint PASS (01)

## Phases
| phase | lane | fires when | state |
|---|---|---|---|
| verify | protocol-lint | always — the run exists to lint a network edit | satisfied — 01 |

## Artifacts
| # | lane | mode | agent | model | artifact | status | verdict |
|---|------|------|-------|-------|----------|--------|---------|
| 01 | protocol-lint | — | protocol-linter | opus | 01-protocol-lint.md | DONE | PASS |
