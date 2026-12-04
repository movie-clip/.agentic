REPORT 2026-12-04-test-targets/01
status:      DONE
verdict:     FAIL
changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no frontmatter error; 2 BLOCKING (rule 9), 0 SHOULD_FIX; 2 UNVERIFIED. Anchor: protocol/authoring.md. Scope: PROTOCOL.md, protocol/orchestrator.md, plugins/agentic-core/agents/producer.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/reviewer.md, plugins/agentic-core/agents/test-engineer.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING F1, rule 9 (Two instructions may not disagree): tech-lead.md:133-134 says integration checks "not whether tests exist"; new bullet :137 makes a missing test for a listed target BLOCKING. see § Findings
  - BLOCKING F2, rule 9: reviewer.md:47-52 takes owed targets from the story's plan; PROTOCOL.md:127-129 says the design plan lists them, or the test lane picks and names them in handoff. see § Findings
  - Q tech-lead (new-style, old-style, no story): yes, tech-lead.md:73-78 covers all three. see § Answers
  - Q reviewer (incl. old-style story, no design plan): no; fails at reviewer.md:50-52 (F2). see § Answers
  - Q acceptance-by-reading-code vs gates.md § 2 and reviewer.md item 1: no contradiction. see § Answers
  - Q tech-lead Mode B item 6 severity vs PROTOCOL.md § 5: agrees. see § Answers

skill_calls:
  - none

risks:
  - UNVERIFIED: PROTOCOL.md:118-119 assumes a testing pack may list rules "always covered"; I opened no project pack to confirm any does.
  - UNVERIFIED: PROTOCOL.md:121 assumes a project lists its user journeys; I opened no profile to confirm where any does.
  - Cross-lane, not one reader: an old story's AC that itself demands a test of a non-target fails review (reviewer.md:42-46), yet test-engineer.md:75 forbids writing it.
  - tech-lead.md:137 judges only targets "the plan lists"; with no design plan nothing in tech-lead.md points Mode B at the test lane's handoff picks (core § 2:128-129).
  - orchestrator.md:828-830 restates core § 2:127-129 (order names targets in definition_of_done) with a cite; accepted on the § 6 precedent of "scope is a fence".

## Orchestrator brief
Verdict FAIL on two rule-9 contradictions; both fixes are wording in one file each.
- § Findings: F1 (tech-lead.md:133-137) and F2 (reviewer.md:47-52), each with what would satisfy it.
- § Answers: the five questions the order's definition_of_done asks, one paragraph each.
- § Checks passed: layer placement, one home for the list, bullet style, orchestrator § 8 split.
No SHOULD_FIX findings. Risks hold two UNVERIFIED premises and two cross-lane gaps that are not contradictions.

## Findings

### F1 — BLOCKING — authoring.md § "Two instructions may not disagree"

- **Where:** `plugins/agentic-core/agents/tech-lead.md:133-134` against `:137`.
- **Claim:** the item's lead paragraph reads "**6. Coverage adequacy.** Not
  whether tests exist — the test lane handles that — but whether they test the
  *contract*". The new bullet under it reads "Every test target the plan lists
  has a test. A missing one is `BLOCKING`."
- **Why it matters:** an integration reviewer reading item 6 is told both not
  to check test existence and to block on a missing one. Whichever it picks,
  its report reads compliant.
- **What would satisfy it:** reword `:133-134` so the lead no longer excludes
  existence, e.g. "**6. Coverage adequacy.** Whether every listed test target
  has a test, and whether each tests the *contract* rather than the
  implementation." The two bullets can stay as they are.

### F2 — BLOCKING — authoring.md § "Two instructions may not disagree"

- **Where:** `plugins/agentic-core/agents/reviewer.md:47-52` against
  `PROTOCOL.md:127-129`. The reviewer reads both (reviewer.md:18).
- **Claim:** core says "The design plan lists a run's test targets ... With no
  design plan, the lane that owes tests picks them by this list and names them
  in `handoff`." reviewer.md:47-48 holds the work to "Every test target the
  story's test plan names", and :50-52 switches to the design plan's
  `test_targets` only for an old per-criterion plan.
- **Why it matters, three cases:**
  - New-style story, no design plan: orchestrator.md:829-830 names no targets,
    the test lane picks its own; the reviewer checks the story's list instead
    and may FAIL on targets no lane was given.
  - Old-style story, no design plan: ":50-52 ... when your inputs carry one,
    and report the rest as not owed" leaves two readings, every test the old
    plan names is owed (item 2's first sentence) or none is.
  - Either style, design plan present: the reviewer and the integration gate
    (tech-lead.md:137, "the plan lists") judge against different lists.
- **What would satisfy it:** make item 2 name one source for every case, the
  one core § 2 names: the design plan's `test_targets` when the inputs carry
  one; with none, the targets the test lane named in its `handoff`. State that
  any other test a story's plan names, per-criterion or not, is not owed. The
  old-style sentence then has nothing left to say and can go.

## Answers

**Can a tech lead reading only PROTOCOL.md and tech-lead.md fill
`test_targets`?** Yes. New-style story: tech-lead.md:73-74 takes the
behaviours the story's plan names. No story: :74-75 picks by core § 2's list.
Old per-criterion plan: :77-78 picks from that plan, and the item's own
citation of core § 2 at :73 gives the criterion. Read only after core § 2 is
read; "that table" at :78 assumes the old plan was tabular, which a prose plan
still satisfies by sense.

**Can a reviewer reading only PROTOCOL.md and reviewer.md tell which tests are
owed, including an old-style story with no design plan?** No. The failing line
is reviewer.md:50-52, see F2.

**Does "the acceptance review accepts a criterion by reading the code"
(PROTOCOL.md:113-114) contradict gates.md § 2 or reviewer.md item 1?** No.
reviewer.md:42-46 already accepts a criterion by locating its implementation
at file:line. gates.md:46-53 asks the gate to confirm the work would produce
the falsifying observation; for a criterion that asks for a regression test,
the test is the code read, and item 2's "item 1 is its acceptance"
(reviewer.md:49) routes it there. The cross-lane consequence for an old AC
that demands a non-target test is in `risks`; it is not two instructions to
one reader.

**Does tech-lead.md Mode B item 6 agree with PROTOCOL.md § 5 on severity?**
Yes. § 5 (PROTOCOL.md:387-391): the finding a failing verdict rests on is
`BLOCKING`, one raised without failing on it is `SHOULD_FIX`. tech-lead.md:137
makes a missing target the ground for `CHANGES_REQUESTED`; :138 raises an
unasked test without resting the verdict on it. Both fit.

## Checks passed

- **Layer placement.** The definition and list sit in core (PROTOCOL.md:110-129).
  Five roles act on them (producer, tech-lead, reviewer, test-engineer,
  orchestrator), so core is the home authoring.md § "One rule, one home" names.
  No repo, framework or tool is named; "testing pack" and "project guardrail"
  are generic layer references.
- **One rule, one home.** The four-entry list and the "not a test target"
  sentence appear only in PROTOCOL.md; producer.md:338, tech-lead.md:73 and
  :138, reviewer.md:47, test-engineer.md:69 and orchestrator.md:828 cite
  "core § 2". orchestrator.md:828-830 overlaps core :127-129, see `risks`.
- **Bullet style.** The new core bullets, tech-lead.md:137-139 and
  orchestrator.md:828-830 each carry one fact under 200 characters per line
  set; no provenance or change history in the added text.
- **orchestrator.md § 8 split** (:938-940): "When to read" and "Send the read"
  are now separate bullets; meaning unchanged.
- **test-engineer.md:56-61 split**: the read-tool rule and its pack exception
  stay in one bullet; the batching rule stands alone. Rule and exception intact.
- **SKILL.md:132-135**: lists `test_targets` at the existing build-go stop; no
  new human stop, and no protocol rule restated.
- **Frontmatter**: `claude plugin validate` passed; no `model:`, `effort:` or
  `tools:` line changed in the four agent files.
