REPORT 2026-12-22-audit-lint-leftovers/02
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    Validation passed; 0 BLOCKING, 0 SHOULD_FIX, 2 UNVERIFIED. Judged: plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/quantitative-researcher.md, plugins/agentic-core/agents/designer.md, protocol/authoring.md, C:\projects\investments\datoro\agentic\project.md (Acceptance spot checks), C:\projects\investments\datoro\agentic\phases.md (review paragraph). Anchor: authoring.md and the core for the agents and the profile; for authoring.md itself, the ten agent files' model lines and AGENT_MODELS in check_report.py.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - none

skill_calls:
  - none

risks:
  - Outside scope: PROTOCOL.md:413-416 (§ 6) and :427-428 (§ 7) disagree for a gate that completed its review while its command printed FAIL. This edit neither causes nor settles it. See § Red-command case
  - UNVERIFIED: authoring.md:111 says fable costs more per token than opus. I opened no price list.
  - UNVERIFIED: authoring.md:112 says nothing measured here shows a lane doing better on fable. I searched no run records for a measurement.

## Orchestrator brief

- Verdict PASS: F1 and F2 are fixed, and the fixes add no new disagreement in any file in scope.
- § Answers to the order: one row per definition-of-done question, with the evidence.
- § Red-command case: the core § 6 and § 7 conflict that stays open, for the owner to rule on.

## Answers to the order

| Question | Answer |
|---|---|
| F1: return sentence against core § 6 | Agrees. It puts the judgment in `verdict`, and the values fit each lane: `CHANGES_REQUESTED` for tech-lead INTEGRATION, `FAIL` for the quant audit. |
| F1: return sentence against core § 7 | Agrees in every case. It sets no status of its own and sends the lane to § 7, so the pair F1 named (`DONE` with a red command) is no longer directed by either agent file. |
| F1: red-command case | No disagreement added. The core's own conflict remains; see § Red-command case. |
| F2: "on every story" (project.md:77) | Agrees with line 114 ("only where a story exists"), lines 142-143 ("`review` when a story exists"), and the `review` row at phases.md:35. |
| phases.md:83-85 against project.md | Agrees. The checks sit inside § "Hard guardrails", where the sentence says they are. It points at them and copies neither. |
| phases.md:83-85 against reviewer.md item 3 | Agrees. Item 3 runs the profile's checks whatever the criteria say; both datoro files describe the same thing. |
| Order with both `mode:` and `lane:` | One reading in all three files: `mode:` decides. `lane: quant` with `mode: AUDIT` is an audit, and the file's `--lane` paragraph then gives `quant-audit`, because it goes by mode. |
| Order with only one of them | One reading. `mode:` alone decides; with `mode:` empty the bracketed lane names map one to one to the modes. With neither, `BLOCKED`. |
| New disagreement from the fixes | None found in the six files. |
| Slot 01's other answers | Unchanged. The fixes did not touch the text they rest on. |

## Red-command case

The case: an integration gate or a quant audit finishes its review, and the command its order names prints FAIL.

- § 6 says a gate that completed its review and found problems is `DONE`, and "not `status: PARTIAL`".
- § 7 says `DONE` requires `verification.result: PASS` unless the order's `verification` was `NONE`.
- The new sentence sends `status` to § 7. A lane that follows it literally returns `PARTIAL`, with its `verdict` unchanged. A lane that reads § 6 first may return `DONE`.
- Every gate reads both sections, so the conflict exists with or without the new sentence. That is why it is not a finding against this edit.
- `check_report.py` accepts either status with a red command, so no check shows which one a lane chose.
- One sentence in § 7 would settle it, saying whether its `PASS` requirement binds a gate that completed its review.
