REPORT 2026-12-22-project-rules-leave-role-files/02
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    Validation passed, exit 0; all three frontmatters parse; F-1 and F-2 fixed; 0 BLOCKING, 0 SHOULD_FIX, 1 UNVERIFIED premise. Files judged: plugins/agentic-core/agents/quantitative-researcher.md, plugins/agentic-core/agents/reviewer.md, plugins/agentic-core/agents/producer.md. Anchor: protocol/authoring.md, checked against the quant packs of tradingview and portfolio.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F-1 is fixed: quantitative-researcher.md:41-43 gives "the methodology doc" a meaning where the pack names none, and no later mention disagrees with `tradingview`'s pack. See § F-1 re-check
  - The new paragraph changes nothing in `portfolio`: its pack names the doc, so the condition is false there. See § F-1 re-check
  - F-2 is fixed: producer.md:116 now reads `<file>:<line>`, and no other path, framework or convention of a specific repo is left in that file. See § F-2 re-check
  - Neither fix introduced a new disagreement. See § New disagreements

skill_calls:
  - none

risks:
  - UNVERIFIED: that `portfolio/agentic/project.md` ships together with this edit. It is still uncommitted; without its "Acceptance spot checks" text the reviewer loses all three checks in `portfolio`.
  - The validator again printed a missing-LICENSE problem and a missing-icon warning for the plugin directory. It states neither changes the result, and neither names a file in scope.

## Orchestrator brief
- verdict: PASS, no findings
- F-1: fixed by quantitative-researcher.md:41-43; no effect in `portfolio`
- F-2: fixed at producer.md:116; nothing similar left in the file
- frontmatter: parses in all three files
- before shipping: commit the `portfolio` profile edit alongside this one
- sections below: F-1 re-check · F-2 re-check · New disagreements

## F-1 re-check

Rule: authoring.md § "Two instructions may not disagree". Each mention of the methodology doc in `quantitative-researcher.md`, read for `tradingview` with the substitute from lines 41-43:

| Line | Directs, in `tradingview` | Against its quant pack |
|---|---|---|
| 3 (`description:`) | nothing; it tells a dispatcher when to use the lane | no conflict |
| 37-39 | does not apply: the pack names no such document, and 41 covers that case | no conflict |
| 58-59 | read the formula's source before researching | agrees with "Source" (110-111) |
| 102-103 | re-derive from the source or anchor the pack names | agrees with 88-93: the primary source, or a hand-computed worked example |
| 107-110 | the source or anchor is the specification, the code is the claim | agrees with 88-90: re-derive from the source, "not from the script" |
| 147, 169-172 | grade a mismatch, and separate "wrong" from "differently defined" | agrees with 75: Strategy 13's departure from its book is disclosed |
| 155-158 | a formula with no source is the finding, unless the project declares it original | agrees with 76-77 and 110-111, and with guardrail 2 of its `project.md` |

A new construction in RESEARCH mode is also covered: the pack asks for an explicit ORIGINAL with its reasoning, which is that declaration. Line 157 forbids shipping a formula under borrowed authority, and an explicit ORIGINAL borrows none.

In `portfolio`, `capabilities/quant.md:32` (§ Sources of truth, always read) names `docs/finance/financial-methodology.md` as "the specification", and the file exists. "Where your pack names none" is false there. The exemption for original constructions opens with "then", so it applies only in that case and does not loosen line 155 for `portfolio`.

## F-2 re-check

Rule: authoring.md § "The four-layer split". `producer.md:116` now reads "the entry exists at `<file>:<line>`", read that line. A search of the file for repo names, source and doc paths and framework names found only network files and `<projectDir>` paths. The drawdown and sector examples (131-132, 326-328) were settled in slot 01 as not findings, and no fix touched them.

## New disagreements

| Checked | Result |
|---|---|
| Lines 41-43 against 37-39 | They split on one condition, whether the pack names a specification document, and each says which case it covers |
| Lines 41-43 against gates.md § 2 | Agree: a primary source or a worked example is an external anchor, which that section asks for |
| Lines 41-43 against `tradingview`'s pack line 100-101 | Agree: the script's comments and `docs/<slug>.md` are not anchors the pack names, so they do not become the substitute |
| producer.md:114-117 | The example still illustrates the rule at 112; no instruction changed |
| Frontmatter | Parses in all three, by the validator and by a separate YAML parse. `model:` and `effort:` match the tables in authoring.md |
