# RUN 2026-12-04-read-tools-short-output
request:      Lint the tool-discipline rule (v0.10.20): the `engineer` and `test-engineer` lanes read files with `Read` and `Grep` and not through `Bash`, send the reads they need in one response, and keep a test run's output short. The rule is in plugins/agentic-core/agents/engineer.md § "Working rules" (three bullets under "Both lanes") and plugins/agentic-core/agents/test-engineer.md § "How to work" (two paragraphs).
agentic_root: C:\projects\investments\.agentic
network:      0.10.20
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

## Open
| kind | from | ref | one-line | state |
|---|---|---|---|---|
| should_fix | 01-protocol-lint | plugins/agentic-core/agents/test-engineer.md:56 | the read-tools paragraph also carries the one-response rule; give that rule its own bold-led paragraph in the next edit to the file (v0.10.22) | CARRIED |
