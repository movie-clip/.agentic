REPORT 2026-12-22-agents-agree-with-protocol/01
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    Validation passed, exit 0; all seven frontmatters parse; 0 BLOCKING, 0 SHOULD_FIX, 1 UNVERIFIED premise. Files judged: plugins/agentic-core/agents/scout.md, plugins/agentic-core/agents/docs-engineer.md, plugins/agentic-core/agents/producer.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/designer.md, plugins/agentic-core/agents/quantitative-researcher.md, plugins/agentic-core/agents/reviewer.md. Anchor: protocol/authoring.md, plus PROTOCOL.md, protocol/orchestrator.md, the hook source and five bound projects' phases.md. This PASS certifies authoring, not fact.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - Each definition_of_done question is answered with its evidence, see § Answers to the order

skill_calls:
  - none

risks:
  - UNVERIFIED: that a held `scout` or `docs-engineer` receives the derived head in a live session. I read `report_head_gate.py`; I did not exercise a hold.
  - `report_head_gate.py` hands over a derived head only on a head/artifact mismatch (lines 291-304). Its holds for a missing head, a missing file or an invalid artifact (240-289) print the fault instead, so "return that one" has no object there. The printed fault directs the lane.
  - The order names the mode in two fields, `lane:` and `mode:`. An order with `lane: integration` and `mode: —` names it by lane; a lane that reads only `mode:` would now report `BLOCKED` where it used to ask. I read "the work order names which" as covering both fields.
  - Not judged, untouched by the diff: tech-lead.md:178-179 and quantitative-researcher.md:146-147 say `status: CHANGES_REQUESTED`. Core § 3 has no such `status` value, and core § 6 reserves that verdict for `tech-lead` INTEGRATION.
  - Outside scope: ARCHITECTURE.md:207 and 301-305 still call the producer "the front door" without the new limit to a change in what the product does.
  - The validator also printed a missing-LICENSE problem and a missing-icon warning for the plugin directory. It states neither changes the result, and neither names a file in scope.

## Orchestrator brief
- verdict: PASS, no BLOCKING and no SHOULD_FIX finding
- blocks dispatch: nothing; no re-lint is owed
- sections below: Answers to the order (one row per definition_of_done question, with evidence)

## Answers to the order

| Question | Answer | Evidence |
|---|---|---|
| Rules 1-9 on the diff | satisfied | No repo path, framework or command is added. No message shape is pasted. No `model:`, `effort:` or `tools:` line changed, and all seven files match their rows in `authoring.md` § "Choosing a model for an agent". Rules 5 and 6 do not apply to agent files. |
| scout.md:106-114 and docs-engineer.md:100-108 against `PROTOCOL.md` § 4 | agree | § 4: every head is checked before the orchestrator routes from it, and a lane held on a mismatched head is "handed the derived one". |
| The same paragraph against `orchestrator.md` § 4 | agree | § 4 checks every head and derives one only when none came back or the check rejects it. The new text says "checked", not "derived". |
| Any sentence left saying the orchestrator derives the head before routing | none in either file | "what the derived head is counted from" (scout.md:117-118, docs-engineer.md:111-112) names no actor and no time, and holds in the mismatch case. |
| producer.md `description:` and "front door" (lines 3, 14-17) against `orchestrator.md` § 2 | agree | The `framing` row fires when "the request changes what the product does", the same clause. STORY mode follows an approved brief, as the `specification` row does. Both defer to `phases.md`. |
| tech-lead.md `description:` (line 3) against § 2 | agrees | "when the project's phases.md fires each" defers to the `design` and `verify` triggers. "Twice in every implementation slice", which contradicted them, is gone. |
| Frontmatter of all seven files | parses | `claude plugin validate` exits 0; a separate YAML load returned `model`, `effort` and `tools` for each. |
| producer.md:357-361 with a tracker | agrees | `orchestrator.md` § 8: the orchestrator commits, and no lane makes a git write. The § 8 case where the human commits is a run in which `build` never fired, so no ticket was worked. |
| producer.md:357-361 without a tracker | agrees | § 8: "you make no git or tracker write, and the human commits". |
| `BLOCKED` for a missing mode (tech-lead.md:41, designer.md:41, quantitative-researcher.md:42) | agrees | Core § 1 uses `BLOCKED` when what a lane needs to start is absent. `orchestrator.md` § 3 treats a missing input as an ordinary reason for it. `REFUSED` is for a guardrail conflict (core § 7). |
| `BLOCKED` for a missing story path (reviewer.md:34) | agrees | Same reading. CHECK mode is exempted at line 30, and all five profiles read fire `review` only on a run that carries a story. |
| scout.md:9-10 against its `tools:` line and output section | agrees | `tools: Read, Write, Glob, Grep` has no `Edit` and no `Bash`. `Write` serves the one report that § "Required output format" asks for. |
