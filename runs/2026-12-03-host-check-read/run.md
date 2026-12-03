# RUN 2026-12-03-host-check-read
request:      Lint the host-check rule (v0.10.19): where a project's `## Tracker` block has a `check` row, the orchestrator reads the host's check on the pull request at lane returns and never waits for it. The rule is in protocol/orchestrator.md § 8, the row in protocol/authoring.md § "Wiring a tracker", and the steps in plugins/agentic-core/skills/orchestrate-feature/SKILL.md (§ "After each head", § "Tracker", § "Close").
agentic_root: C:\Users\MOVIEC~1\AppData\Local\Temp\claude\934a642ee8408f1c\fdeb40c9-c0f8-4204-bbe0-c7c36814d974\scratchpad\agentic-0.10.19
network:      0.10.19
project:      none
story:        NONE
status:       CLOSED
phase:        close
plan:         v2
budget:       2 — protocol-lint 1, re-lint after the three findings 1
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
| should_fix | 02-protocol-lint | protocol/orchestrator.md:935 | the When to read bullet is 214 chars and holds two facts (when to read; send the read with the head's ledger call); split it in the next edit to the file | CARRIED |

## Replans
| plan | because | change |
|---|---|---|
| v2 | 01-protocol-lint FAIL: `not read` was neither a verdict nor a `skipped` reason; no entry was stated for a red verdict; "never trigger a check" contradicted the push § 8 orders | the entry is `check <name> PASS or FAIL (<short sha>)`, replaced by each later verdict, or `skipped (not read)`; the hard limit forbids re-running, cancelling and starting a check by hand; the Red and close bullets split; one re-lint added; budget 1 → 2 |
