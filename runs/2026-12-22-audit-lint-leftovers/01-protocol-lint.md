REPORT 2026-12-22-audit-lint-leftovers/01
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    Validator exit 0; 2 BLOCKING, 2 UNVERIFIED. Judged: plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/quantitative-researcher.md, plugins/agentic-core/agents/designer.md, protocol/authoring.md, C:\projects\investments\datoro\agentic\project.md (§ Acceptance spot checks). Anchor: authoring.md for the agents and the profile; for authoring.md itself, the ten agent files' model lines and AGENT_MODELS in check_report.py.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING F1, tech-lead.md:177-179 and quantitative-researcher.md:151-153: "`status: DONE` either way" disagrees with core § 7 when the gate's own command printed FAIL; neither text says which wins. See § F1
  - BLOCKING F2, datoro/agentic/project.md:77: "on every change" disagrees with lines 114 and 142-143 of the same file, where `review` runs only when a story exists. See § F2
  - SHOULD_FIX, quantitative-researcher.md:151-152: the return sentence gives no verdict for an audit whose only findings are MINOR. See § Answers to the order

skill_calls:
  - none

risks:
  - UNVERIFIED: authoring.md:111 says fable costs more per token than opus. I opened no price list.
  - UNVERIFIED: authoring.md:112 says nothing measured here shows a lane doing better on fable. I searched no run records for a measurement.
  - Outside scope: datoro/agentic/phases.md § "What the gates run" says `review` has "no repo-specific variation here". The new spot checks are one, so that sentence is now stale.
  - An order with `lane: quant` and `mode: AUDIT` (the ledger example at orchestrator.md:68 pairs them) gives two signals under the new bracket text. I found no saved order that does this, so I could not judge whether it happens.

## Orchestrator brief

- Verdict FAIL: two BLOCKING findings, both small rewordings. The main session that authored the edit fixes them.
- § F1: the new return sentence against core § 7, in tech-lead.md and quantitative-researcher.md.
- § F2: "on every change" in datoro's spot checks.
- § Answers to the order: one row per definition-of-done question, with the evidence.
- designer.md and authoring.md have no finding.

## F1

- **Rule:** authoring.md § "Two instructions may not disagree".
- **Where:** `plugins/agentic-core/agents/tech-lead.md:177-179`, `plugins/agentic-core/agents/quantitative-researcher.md:151-153`, against `PROTOCOL.md:427-428` (§ 7).
- **Finding:** the new text says to return `status: DONE` either way, and that `verification.result` reports only what the command printed. Core § 7 says `DONE` requires `verification.result: PASS` unless the order's `verification` was `NONE`.
- **Case:** the integration gate runs the project's checks and they print FAIL. The agent file directs `DONE` + `FAIL`; core § 7 forbids that pair. The same holds for an audit whose named test command fails.
- **Consequence:** the lane picks one and nothing records which. `check_report.py` accepts `DONE` + `CHANGES_REQUESTED` + `result: FAIL` for `integration`, and `DONE` + `FAIL` + `result: FAIL` for `quant-audit`, so no check catches the choice.
- **New with this edit:** the old line paired `DONE` with `result: PASS`, so it did not reach this case.
- **Satisfied by:** stating which wins, in one place. Preferred: core § 7 says a gate that completed its review is `DONE` whatever its command printed, and the `PASS` requirement binds the other lanes. That edit puts `PROTOCOL.md` in the re-lint's scope. Otherwise each agent file names the red-command case and says how it stands to § 7.

## F2

- **Rule:** authoring.md § "Two instructions may not disagree".
- **Where:** `C:\projects\investments\datoro\agentic\project.md:77`, against lines 114 ("only where a story exists") and 142-143 ("`review` when a story exists") of the same file.
- **Finding:** the paragraph says the `review` gate checks these "on every change". In datoro `review` does not fire on a run without a story, which phases.md § "The short run" calls most work.
- **Consequence:** the section is always-read. The orchestrator is told both that `review` covers every change and that it does not fire, and `integration` may leave a null-rendered-as-zero to a gate that never runs.
- **Satisfied by:** "on every story", the wording `portfolio/agentic/project.md:64` already uses. If the checks are meant for storyless changes too, name the gate that runs them there.

## Answers to the order

| Question | Answer |
|---|---|
| Return sentence against core § 3 and § 6 | Agrees. The four status values and the verdicts per lane match. It disagrees with § 7 (F1). |
| Return sentence against `check_report.py` | Agrees. Run on probe reports: `integration` DONE with PASS or CHANGES_REQUESTED exits 0; `quant-audit` DONE with PASS or FAIL exits 0. The old `status: CHANGES_REQUESTED`, and that verdict from `quant-audit`, exit 1. |
| Other status or verdict the core does not give the lane | None left in either file. tech-lead.md's other `CHANGES_REQUESTED` lines name the verdict. |
| `FAIL` for an audit with findings | Agrees with gates.md § 1 and with orchestrator.md § "A gate that fails routes; it does not stop the run", which lists `quant-audit`. |
| Audit with only MINOR findings | Not stated in the file. Core § 5 lets a report raise findings it does not fail on, so this is a gap and not a contradiction. Adding "MINOR alone is a `PASS`, its findings in `handoff`" closes it, if that is the intent. |
| Lane names in brackets | Correct in all three files: `design`/`integration`, `quant`/`quant-audit`, `ux`/`ux-review` match core § 2 and `LANES`, and each file's own `--lane` paragraph. |
| "in `mode:` or by its `lane:`" | No text in the protocol, the skills or the agent files requires `mode:` for these three lanes. Core § 2 only lists its values. |
| Reason added to `Never fable` | Contradicts nothing in its section or in protocol-linter.md rule 3. No agent file declares fable, and `AGENT_MODELS` excludes it. |
| Spot checks against guardrail 5 and the packs | Agree. Check 1 matches frontend.md § "Guardrails, in code terms"; check 2 matches testing.md § "Mocking conventions". The `review` lane has no pack, so the profile is their home. |
| Will reviewer.md item 3 find them | Yes. They sit inside § "Hard guardrails", which the index marks always-read. |
| Tool or artifact the `review` lane lacks | None. Both checks need only `Read` and `Grep`, and neither names an `mcp__project__*` tool, which datoro does not have. |
