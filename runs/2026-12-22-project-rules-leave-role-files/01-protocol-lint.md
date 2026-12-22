REPORT 2026-12-22-project-rules-leave-role-files/01
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    Validation passed, exit 0; all three frontmatters parse; 2 BLOCKING, 0 SHOULD_FIX, 1 UNVERIFIED premise. Files judged: plugins/agentic-core/agents/quantitative-researcher.md, plugins/agentic-core/agents/reviewer.md, plugins/agentic-core/agents/producer.md. Anchor: protocol/authoring.md, checked against the profiles and packs of portfolio and tradingview.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F-1 BLOCKING, quantitative-researcher.md:37-39 against 97-106 and 151-154: the new "where it names one" admits a project with no methodology doc, and the later steps still require one. In `tradingview` they contradict its pack. Rule: authoring.md § Two instructions may not disagree. See § F-1
  - F-2 BLOCKING, producer.md:116: `dashboard-fields.md:289` is a file of the `portfolio` repo, left in a role file. Rule: authoring.md § The four-layer split. See § F-2
  - Every rule the diff removes still reaches its lane in `portfolio`; none is lost. See § Where each removed rule now lives
  - reviewer.md reads correctly for `tradingview`; quantitative-researcher.md does not, because of F-1. See § Other questions in the order

skill_calls:
  - none

risks:
  - UNVERIFIED: that `portfolio/agentic/project.md` is committed together with this edit. Its "Acceptance spot checks" text is uncommitted; if v0.10.36 ships without it, the reviewer loses all three checks in `portfolio`.
  - `budget`, `datoro`, `los-tres/client` and `impact` also bind `reviewer`, and received the three checks from the role file until now. A search of their profiles and product or story packs found no spot-check list. Whether any of them wants one is the owner's call.
  - producer.md:131-132 and 326-328 use drawdown and sector examples from an investment product. They name no path, framework or convention, so they are not findings.
  - reviewer.md:59 (golden artifacts) and :75 (a contract doc that lags the schema) assume artifacts some projects lack. authoring.md § The project tool server treats goldens as part of the shared contract, and both lines are inert where the artifact is absent. Not findings.
  - The validator also printed a missing-LICENSE problem and a missing-icon warning for the plugin directory. It states neither changes the result, and neither names a file in scope.

## Orchestrator brief
- verdict: FAIL, two BLOCKING findings, both small wording fixes
- F-1: quantitative-researcher.md needs to say what replaces the methodology doc where the pack names none
- F-2: producer.md:116 needs a generic file name in its example
- not at fault: no removed rule is lost in `portfolio`; the frontmatter parses; reviewer.md is clean
- owner of both fixes: the main session (authoring.md § Linting a network edit, step 3), then one re-lint
- before shipping: commit the `portfolio` profile edit alongside this one
- sections below: F-1 · F-2 · Where each removed rule now lives · Other questions in the order

## F-1

- **Rule:** authoring.md § "Two instructions may not disagree". A lane's agent file and its pack are read together.
- **Where:** `plugins/agentic-core/agents/quantitative-researcher.md:37-39`, added by the diff, against lines 98-106 and 151-154, which it leaves unconditional.
- **What disagrees:**

| Situation | The agent file directs | `tradingview/agentic/capabilities/quant.md` directs |
|---|---|---|
| Auditing a script, no methodology doc exists | 98-99: re-derive "from the methodology doc's formula". 103-104: "The doc is the specification" | 88-93: re-derive from the cited primary source, or from a hand-computed worked example |
| An original construction (`volume_profile.pine`, `systemic_stress_dashboard.pine`) | 151-152: "If the methodology doc has no section for what is being computed, that is the finding" | 76-77 and 110-111: an original construction is legitimate when declared; its anchor is a worked example or internal consistency |

- **Also:** line 39, "Everything you assert is measured against it", has no referent when no document is named.
- **Consequence:** a quant-audit in `tradingview` either files a finding on every script because no doc has a section for it, or drops the rule silently. The nearest file to mistake for the doc is `docs/testing-methodology.md`, which holds the verification method, or `docs/<slug>.md`, which the pack (100-101) says is not an anchor.
- **What satisfies it:** state the substitute once, at lines 37-39, so it governs every later mention. For example: "Where your pack names none, read 'the methodology doc' below as the source or anchor your pack names for the formula. A construction the project declares as original is then not an invented formula." Rewording 98-106 and 151-154 to the same effect also satisfies it.

## F-2

- **Rule:** authoring.md § "The four-layer split": a role file must not contain "any path, framework or convention from a specific repo".
- **Where:** `plugins/agentic-core/agents/producer.md:116`, "the entry exists at `dashboard-fields.md:289`". The diff does not touch this line; the order's non_goals admit it because it carries a repo's path.
- **Evidence:** the file is `portfolio/docs/contracts/dashboard-fields.md`.
- **Consequence:** the producer of every other project reads an example that names a file its repo does not have.
- **What satisfies it:** a placeholder in both the citation and the sentence after it, such as "the entry exists at `<file>:<line>`", read that line.

## Where each removed rule now lives

All locations are in `portfolio/agentic/`. Every section named is in its file's "Always read" list.

| Removed from the role file | Reaches the lane through |
|---|---|
| Methodology doc as the specification | `capabilities/quant.md` § Sources of truth (line 32: "the specification", path given); also guardrail 1 in `project.md`. quantitative-researcher.md:37 tells the lane to read it |
| "Guardrail one" as the lane's own | `capabilities/quant.md:3-4`, "the pack behind guardrail one"; `project.md` guardrail 1 |
| Ceiling on synthetic history | `capabilities/quant.md` § The truth classes (line 92: "at most `synthetic`, never `verified`") and § Definition of done (line 343) |
| Withheld distinct from unavailable | `capabilities/quant.md` § The truth classes (97-99, collapsing them is `CRITICAL`); `project.md` guardrail 4 |
| Three acceptance spot checks | `project.md:64-70`, inside § Hard guardrails: badge, dash, market-data mock, all three word for word in substance. Uncommitted |
| Precedent-driven placement | `capabilities/product.md` § Where the plan lives (56-58 name the sibling; 60-69 how to find it) |

## Other questions in the order

| Question | Answer | Evidence |
|---|---|---|
| quantitative-researcher.md for `tradingview` | no, F-1 | The other new lines do read correctly: the pack names its guardrails (1, 2, 3) at lines 3-5, and both trust passages now apply only "where the project defines" classes |
| reviewer.md for `tradingview` | yes | Item 3 is conditional: "Where the profile's guardrails list checks". That profile lists none, so nothing is run |
| Repo path, framework or convention left | one: producer.md:116 (F-2) | None found in the other two files. The lines considered and not filed are in `risks` |
| reviewer.md item 3 against the rest of the file | agrees | The bind step reads the profile's always-read sections, which hold the checks; line 68 lets a `FAIL` cite a guardrail |
| reviewer.md `description:` | agrees | "runs the acceptance spot checks the project's profile lists" matches item 3 |
| quantitative-researcher.md `description:` | agrees with the opening | "owns the correctness of the mathematics" matches lines 9-10. Its "against the methodology doc" is covered once F-1 defines the term |
| Frontmatter | parses in all three | Validator exit 0. `model:` and `effort:` match the tables in authoring.md § Choosing a model for an agent |
| Rules 5, 6, 7 | not applicable | Agent files carry no index, and the diff adds no command |
| Rules 2, 8 | satisfied | The diff pastes no message shape, restates no protocol rule and adds no change history |
