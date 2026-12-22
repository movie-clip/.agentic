# RUN 2026-12-22-project-rules-leave-role-files
request:      Lint one text change (v0.10.36): the lines that carried one project's rules leave three role files. quantitative-researcher.md no longer names `docs/finance/financial-methodology.md`, "guardrail one", the Pydantic model or the synthetic-history ceiling; it reads the specification its pack names. reviewer.md no longer lists three trust-state checks; it runs the acceptance spot checks the profile's guardrails list, and `portfolio/agentic/project.md` now lists those three. producer.md no longer says placement "in this project" is precedent-driven. Finding 2 of the prompt audit of 2026-12-22.
agentic_root: C:\projects\investments\.agentic
network:      0.10.36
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
| 01 F-1: quantitative-researcher.md still requires a methodology doc where the pack names none | protocol-lint | 1 | 2 | — |
| 01 F-2: producer.md:116 names a `portfolio` file | protocol-lint | 1 | 2 | — |

## Replans
| plan | because | change |
|---|---|---|
