# RUN 2026-12-22-audit-lint-leftovers
request:      Lint one text change (v0.10.39): four small corrections the lints of v0.10.35 to v0.10.37 filed. tech-lead.md and quantitative-researcher.md told a gate to return `status: CHANGES_REQUESTED`, which is not a status; they now put the judgment in `verdict`, and the quant audit's is `FAIL`. tech-lead.md, quantitative-researcher.md and designer.md say a mode can be named by `mode:` or by `lane:`. authoring.md gives `Never fable` its reason. And `datoro`'s profile gains two acceptance spot checks under its guardrail 5, which the reviewer applied there from its own file until v0.10.36.
agentic_root: C:\projects\investments\.agentic
network:      0.10.39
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
| 01 F1: "DONE either way" disagrees with core § 7 when the gate's command fails | protocol-lint | 1 | 2 | — |
| 01 F2: datoro's spot checks said "every change"; review runs on stories | protocol-lint | 1 | 2 | — |

## Replans
| plan | because | change |
|---|---|---|
