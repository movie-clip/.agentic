REPORT 2026-12-03-intake-counts-request/01
status:      DONE
verdict:     FAIL
changed:
  - none
verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, 0 parse errors. Linted protocol/orchestrator.md and plugins/agentic-core/skills/orchestrate-feature/SKILL.md against protocol/authoring.md. 1 BLOCKING (rule 9), 0 SHOULD_FIX. 0 premises UNVERIFIED.
contract_notes:
  - none
pack_corrections:
  - none
handoff:
  - BLOCKING F1 (rule 9) protocol/orchestrator.md:50 and :505 — the budget derivation is "from the Phases table" and "falls out of" `## Phases`, which excludes the request-ordered dispatch :519-523 now counts; see § F1
skill_calls:
  - none
risks:
  - none

## Orchestrator brief
Verdict FAIL on one rule-9 contradiction between the new paragraph and the unchanged budget source lines.
- § F1 — the finding, the lines and the fix.
- § Checked — the other contradiction checks the order named, all held.

## F1
Rule: authoring.md § "Two instructions may not disagree".

New text, protocol/orchestrator.md:519-521: "A dispatch the request itself orders is counted. ... That is a triggered dispatch and belongs in the intake number." SKILL.md:99-100 now agrees with it: "from the triggered rows and from any dispatch the request itself orders".

Unchanged text it contradicts, which the orchestrator reads at the moment it writes the number:
- protocol/orchestrator.md:50, the ledger template: `budget: <n> — <the derivation, from the Phases table>`. A requested prototype or gate re-run is not a `## Phases` row, so a ledger filled from the template leaves it out.
- protocol/orchestrator.md:505: "At intake, once `## Phases` is filled in, the budget falls out of it". This again names Phases as the only source.

Consequence: an orchestrator writing the `budget:` line from the § 1 template leaves out the requested dispatch. Its run then hits `spent == budget` and owes a `## Replans` row for work the request ordered, which is exactly the outcome the edit exists to prevent. The new text also calls the request-ordered dispatch "a triggered dispatch", while :537 and § 2 use "triggered" for a Phases clause that fired. The word does not settle which source wins.

What would satisfy it: make :50 and :505 name both sources. For example, :50 `<the derivation: the Phases table, plus any dispatch the request orders>`, and :505 "...the budget falls out of it and the request (below):". Alternatively, drop "triggered" at :521 and say "it is a derived dispatch, like a Phases row". Any wording where the template line and :505 no longer limit the derivation to `## Phases` satisfies it.

## Checked
- **Layer and home (rules 1, 2).** The rule lives once, in orchestrator.md § 3, and is for the dispatcher. SKILL.md:99-101 cites § 3 and adds a source, not a second definition. Neither file names a repo path or a project's lane.
- **"Derive it, do not pad it" (:512-517).** The new paragraph distinguishes counted work from slack and does not contradict it.
- **The ceiling (:530-534).** Twice the original budget now includes requested dispatches. That is consistent with "original": the intake number is the original.
- **Re-plans (:525-528, :577-589).** They are unchanged in force. A requested dispatch counted at intake owes no Replans row, and one missed still does.
- **SKILL.md intake step 5 (:92-97) and "Before a dispatch" (:131-133).** Step 5 still gives every Phases row a verdict. The build-go plan presents "the dispatch count, the budget", which now includes the requested dispatch. These agree.
- **grill-plan.** It has no budget or dispatch-count text (grep of skills/**/SKILL.md), so there is nothing to contradict.
- **Style (rule 8).** The new paragraph has five short sentences, one fact each. The rationale ("Padding is slack for what might happen") is a behaviour-changing why, not provenance.
- Anchor: authoring.md, which is not under edit. Neither scoped file has frontmatter, so rules 3, 4 and 7 do not apply.
