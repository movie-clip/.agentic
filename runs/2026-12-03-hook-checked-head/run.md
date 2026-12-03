# RUN 2026-12-03-hook-checked-head
request:      Lint the head-check rule (v0.10.18): in protocol/orchestrator.md § 4 "Validate every artifact, derive every head", a head file the handback hook saved is already checked and is not checked a second time; the checklist line and the "Validate first" bullet in plugins/agentic-core/skills/orchestrate-feature/SKILL.md § "After each head" follow.
agentic_root: C:\projects\investments\.agentic
network:      0.10.18
project:      none
story:        NONE
status:       CLOSED
phase:        close
plan:         v3
budget:       3 — protocol-lint 1, re-lint after the two findings 1, re-lint after the PROTOCOL.md wording 1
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

## Replans
| plan | because | change |
|---|---|---|
| v2 | 01-protocol-lint FAIL: PROTOCOL.md § 4 still had the orchestrator validating every artifact, and the skip was keyed on any head file on disk | PROTOCOL.md § 4 reworded and added to scope; the skip is limited to a file the hook saved at this hand-back, with a bullet for a file found on resume; one re-lint added; budget 1 → 2 |
| v3 | 02-protocol-lint FAIL: the reworded PROTOCOL.md sentence said the orchestrator derives the head, where orchestrator.md section 4 transcribes a returned one | "and derives it" dropped; the second and last re-lint added; budget 2 → 3 |
