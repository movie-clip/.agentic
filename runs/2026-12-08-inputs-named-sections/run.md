# RUN 2026-12-08-inputs-named-sections
request:      Lint one text change (v0.10.28): a lane reads the sections an inputs line names with §, not the whole file. The rule is one bullet added to PROTOCOL.md § 2, after the bullet "inputs are paths. Open them."
agentic_root: C:\projects\investments\.agentic
network:      0.10.28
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
| should_fix | 02-protocol-lint | PROTOCOL.md:106 | first new bullet is 207 chars, over the 200 limit (style, not blocking) | CARRIED |

## Closed
| kind | from | absorbed by | one-line |
|---|---|---|---|

## Rounds
| finding | lane | round | of | caused by |
|---|---|---|---|---|

## Replans
| plan | because | change |
|---|---|---|
