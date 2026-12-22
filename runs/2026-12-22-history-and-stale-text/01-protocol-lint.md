REPORT 2026-12-22-history-and-stale-text/01
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    Validation passed; 12 hunks judged, 0 BLOCKING, 0 SHOULD_FIX, 1 UNVERIFIED premise. Files judged: protocol/authoring.md, protocol/orchestrator.md, protocol/packs.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/skills/agentic-protocol/SKILL.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md. Anchor: protocol/authoring.md; for authoring.md itself, the frontmatter and text of the ten agent files.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - No rule is lost in any of the 12 hunks. See § Hunk by hunk
  - No agent file is a stub, and what § "Degrading gracefully" protected is still required. See § The removed stub section
  - The thinking paragraph, the `haiku` row and tech-lead.md item 7 each agree with the text around them. See § The three reworded passages
  - No cross-reference points at removed or renamed text. See § Cross-references

skill_calls:
  - none

risks:
  - UNVERIFIED: authoring.md:176-177, that no agent frontmatter key turns thinking on or off and that `effort` sets how much a lane does. I confirmed only that no agent file here uses such a key.
  - No text says what the orchestrator does when a profile names an agent that does not exist. The removed section covered stubs, not that case, so the diff did not cause the gap.
  - orchestrator.md:359, the heading "Phases, not a route", still contrasts with the removed design. The diff does not touch it, and it misdirects nobody.
  - scripts/check_report.py:1537 cites SKILL.md § "Validate the artifact against its head", a heading that no longer exists. It is out of scope and older than this diff.
  - The validator also reported a missing LICENSE and a missing icon for the plugin directory. It says neither changes the result, and neither concerns a file in scope.

## Orchestrator brief
- verdict: PASS, no BLOCKING and no SHOULD_FIX finding; no re-lint is needed
- all 12 hunks remove history, a comparison with a removed design, or a stale claim; no rule is lost
- the stub section had no case left to apply to, and one of its two options contradicted orchestrator.md § 7
- not certified: the harness claim about thinking in authoring.md:176-177 (see `risks`)
- sections below: Hunk by hunk · The removed stub section · The three reworded passages · Cross-references · Rules applied

## Hunk by hunk

| # | Where | What left | Rule, reason or step lost |
|---|---|---|---|
| 1 | tech-lead.md:86-87 | "predates this rule" | none; same condition, same instruction |
| 2 | tech-lead.md:163-165 | the story of the copy that lost `round:` | none; the reason stays: a copy drifts |
| 3 | agentic-protocol/SKILL.md:31-32 | "This skill once carried a full copy" | none; the reason and "don't paste, point" both stay |
| 4 | orchestrate-feature/SKILL.md, before § The request | § "Degrading gracefully" | none; see the next section |
| 5 | authoring.md:135 | "was the occupant" | none; the tier's criterion is unchanged |
| 6 | authoring.md:174-179 | thinking inherited from the session | none; it was a claim about the harness, not a rule. The `maxTurns` instruction is unchanged |
| 7 | orchestrator.md:143 | "now" | none; `check_report.py:1418` does fail on the mismatch |
| 8 | orchestrator.md:184 | "Nothing above changes and hand-editing still works" | none; `Rounds` and `Replans` are still written by hand, and `ledger.py:42` says they are deliberately absent. Nothing forbids other hand edits |
| 9 | orchestrator.md:388-395 | the comparison with `route: express` and a route menu | none; the reason to record the false clause stays, and so does its re-read every turn |
| 10 | orchestrator.md:543-546 | "A route name was chosen before the run knew anything" | none; what the budget measures stays |
| 11 | orchestrator.md:837-839 | "Lanes that resolved a relative one went looking" | none; the consequence is kept in the present tense |
| 12 | packs.md:59 | "now" | none |

## The removed stub section

All ten files in `plugins/agentic-core/agents/` are complete definitions, 116 to 426 lines long. Each has `model:`, `effort:`, `tools:` and working sections, so none is a stub and the section's condition was never true.

| What the section required | Where a reader of the skill still meets it |
|---|---|
| Do not pass off the main session's output as a specialist's | orchestrator.md § 7: the main session writes only the run dir, and every other edit is a work order. § 4: a report you corrected "is no longer its report" |
| Tell the user when work ran without isolation | orchestrator.md § 7, "`dispatched: 0` is a disclosure". SKILL.md:283-286 gives the sentence to say |
| Offer to run the lane in the main session | nowhere, correctly: it contradicted § 7 and the skill's own "The one boundary" (SKILL.md:22-25) |
| Offer to pause and build the agent | nowhere; it applied only to a stub |

The skill tells its reader to read orchestrator.md in full (SKILL.md:12-17), so § 4 and § 7 reach that reader. The `dispatched: 0` sentence covers a run with no dispatch at all. In a run with some dispatches, the § 7 ban is what holds.

## The three reworded passages

| Passage | Verdict | Evidence |
|---|---|---|
| authoring.md § "Thinking and `maxTurns`" | agrees with § "Effort is the second dial, and it is not the model" | That section says `effort` decides how hard a model works, and the new text says it sets how much thinking a lane does. A lane with no `effort:` line takes the session's level, which is about effort and does not conflict |
| Any other file saying a session's thinking setting reaches a lane | none | A search for "thinking" outside `runs/` finds only this section and an unrelated comment at `check_report.py:126` |
| authoring.md:135, `haiku` row | agrees with the paragraph it points at (137-142) | The second half is the artifact's structure: a script derives the head, but indexing the document is comprehension. scout.md:61-90 requires such a brief. The `sonnet` row and scout.md:5 agree |
| tech-lead.md item 7 | same instruction | Before and after: pick the targets from that plan, the rest is not owed. producer.md:347 forbids new plans of that kind, so the sentence still reaches only the older stories |

## Cross-references

| Removed or renamed | References found |
|---|---|
| "Two things `effort` does not control" | none in the network files, scripts, `evals/`, `corpus/`, or the sibling projects' `agentic/`, `.claude/` and `CLAUDE.md` |
| "Degrading gracefully" | none in the same places |
| Section numbers | unchanged; the diff adds or removes no numbered section |

The search of the tracked network files, `evals/` included, also joined wrapped lines. authoring.md's `## Contents` lists only `##` sections, so the renamed `###` heading owes it no edit. ARCHITECTURE.md:73, 80 and 120 keep the route comparison in their own words and point at nothing removed.

## Rules applied

| Rule | Result |
|---|---|
| Frontmatter parses | yes, by the validator |
| 1 Four-layer split | satisfied; no repo path, framework or lane binding is added |
| 2 One rule, one home | satisfied; no shape or rule is restated |
| 3, 4 Model and effort | all ten agent files match both tables in authoring.md; no file sets `maxTurns`, as line 179 says |
| 5, 6, 7 Index, always-read, tool premises | not applicable; no pack or profile is in scope, and no command is added |
| 8 Written for a model | satisfied; the diff removes provenance and adds none |
| 9 Instructions agree | satisfied; hunk 4 also removes a contradiction with orchestrator.md § 7 |
