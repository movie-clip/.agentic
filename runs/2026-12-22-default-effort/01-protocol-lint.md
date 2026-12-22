REPORT 2026-12-22-default-effort/01
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    protocol/authoring.md and plugins/agentic-core/agents/protocol-linter.md: 0 findings. Anchor: the other nine agent files, 9 of 9 match the effort table. No agent file states a default effort. Unverified premises: 1.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - none

skill_calls:
  - none

risks:
  - UNVERIFIED: `protocol/authoring.md:150-152` says an agent with no `effort:` line takes the session's or an environment variable's level. The order excluded the docs lookup, so I did not confirm it.
  - The order says the edit makes no claim about the default. It names no default level, but it does claim where the level comes from, as above.
  - Outside scope: `ARCHITECTURE.md:260-265` says the docs do not say which level applies on a model other than the session's. `authoring.md:151` states the session's level without that limit.
  - Outside scope: `ARCHITECTURE.md:260-261` still states a Claude Code default effort, `medium` for the current models. `TECH-DEBT.md:75` (TD-43) states it too, and describes the old `xhigh` sentence as current.

## Orchestrator brief

PASS, no finding under any rule. Nothing to route.
- § Effort lines against the table: the nine anchor files, plus the linter's own.
- § Agreement of the changed passages: the two passages against each other and the rest of the section.

## Effort lines against the table

Each `effort:` line read from disk, against the table in `protocol/authoring.md` § "Effort is the second dial, and it is not the model".

| Agent file | On disk | Table | Match |
|---|---|---|---|
| designer | high | high | yes |
| producer | high | high | yes |
| test-engineer | high | high | yes |
| quantitative-researcher | medium | medium | yes |
| tech-lead | medium | medium | yes |
| reviewer | medium | medium | yes |
| docs-engineer | medium | medium | yes |
| scout | medium | medium | yes |
| engineer | low | low | yes |
| protocol-linter (a subject, not anchor) | medium | medium | yes |

A search of `PROTOCOL.md`, `protocol/`, the agent files and the skills found no remaining statement of Claude Code's default effort.

## Agreement of the changed passages

- `protocol-linter.md:53` names the session's level; `authoring.md:151` adds an environment variable. The row is a shorter form of the rule, and both direct the same action: a missing `effort:` line is a finding.
- `authoring.md:81`, on frontmatter that does not parse, also says the lane runs on the session's default effort. It agrees.
- `authoring.md:154` calls `medium` the network's baseline. The new paragraph does not present a baseline as a fallback, so the two agree.
- The plugin validator exited 0. Its missing-licence and missing-icon messages concern plugin directory submission and name neither scoped file.
