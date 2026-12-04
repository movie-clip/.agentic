REPORT 2026-12-04-test-targets/02
status:      DONE
verdict:     FAIL
changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no frontmatter error; F1 and F2 closed; 2 new BLOCKING (rule 9), 0 SHOULD_FIX; 0 UNVERIFIED. Anchor: protocol/authoring.md. Scope: PROTOCOL.md, protocol/orchestrator.md, plugins/agentic-core/agents/producer.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/reviewer.md, plugins/agentic-core/agents/test-engineer.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F1 closed: tech-lead.md:134-136 now leads "Every test target has a test"; the "Not whether tests exist" phrase is gone from every scoped file.
  - F2 closed: reviewer.md:47-50 names the design plan's test_targets, else the test lane's handoff, matching PROTOCOL.md:127-129; the old-style sentence is gone.
  - BLOCKING F3, rule 9: tech-lead.md:78-79 makes any criterion asking for a test a target; PROTOCOL.md:124-125 says wording etc. are not targets; Mode B :140 and :141 then disagree. see § Findings
  - BLOCKING F4, rule 9: with no design plan, reviewer.md:51-52 says a non-target criterion owes no test, while :42-46 grades an AC demanding a test GAP when it has none. see § Findings
  - Q reviewer, design plan in inputs: yes, reviewer.md:48-49. No design plan: no, for a criterion that itself asks for a test; fails at reviewer.md:51-52 (F4). see § Answers
  - Q integration and acceptance judge the same list in every case: yes, tech-lead.md:138-139 and reviewer.md:48-50, fed by orchestrator.md:831-832. see § Answers

skill_calls:
  - none

risks:
  - reviewer.md:3 (description, unchanged) says the reviewer "verifies the test plan was actually delivered"; item 2 now owes only targets. The dispatcher reads it, not the reviewer's body, so not a rule-9 finding.
  - tech-lead.md:138 "the plan" is unqualified, while :73 and :78 use "plan" for the story's test plan; the design plan is meant (orchestrator.md:831-832). Clear in context, so not filed.
  - Slot 01 risk 5 stands: orchestrator.md:828-830 restates core PROTOCOL.md:127-129 with a cite; accepted on the same precedent as slot 01.
  - Slot 01 UNVERIFIED premises: I opened los-tres testing.md:105 ("What must always be covered") and saw listed journeys (J4, J7 at :89, :307); both premises hold for that project.

## Orchestrator brief
Verdict FAIL. Slot 01's F1 and F2 are closed; the fix for slot 01 risk 3 opened two new rule-9 contradictions with one root.
- § Findings: F3 (tech-lead.md:78-79 against PROTOCOL.md:124-125 and Mode B :140-141) and F4 (reviewer.md:51-52 against :42-46), each with what would satisfy it. One core edit can close both.
- § Answers: the four questions the order's definition_of_done asks.
- § Checks passed: the fixes judged against unchanged text; frontmatter; layer and one-home.
No SHOULD_FIX findings.

## Findings

### F3 — BLOCKING — authoring.md § "Two instructions may not disagree"

- **Where:** `plugins/agentic-core/agents/tech-lead.md:78-79` against
  `PROTOCOL.md:124-125`; and inside Mode B, `tech-lead.md:140` against `:141`.
- **Claim:** tech-lead.md:78-79 reads "A criterion that itself asks for a test
  is a test target." Core reads "Wording, markup order, style text, and config
  or source text are not test targets, unless a project guardrail fences them."
  The tech lead reads both (tech-lead.md:25, :73 cites core § 2).
- **Why it matters:** take a criterion "a test pins the disclaimer wording",
  no guardrail. In DESIGN, item 7 lists it in `test_targets` and core § 2
  excludes it. In INTEGRATION the same lane then holds :140 ("A test target
  with no test is `BLOCKING`", the plan lists it) and :141 (a test of what core
  § 2 says is not a target is a `SHOULD_FIX` to remove it). Whichever it picks,
  its report reads compliant. The sentence also defines a class of target
  outside core § 2, the list's one home, so the test lane picking by core's
  list with no design plan never sees it.
- **What would satisfy it:** state the rule once, in core § 2, and say which
  wins. Either add it to the list at PROTOCOL.md:116-122 ("an acceptance
  criterion that itself asks for a test") and make :124-125 read "... are not
  test targets, unless a project guardrail fences them or a criterion asks for
  the test"; or reword it so such a criterion is a target only when its
  behaviour is already on the list. Then delete tech-lead.md:78-79's last
  sentence, which core now carries.

### F4 — BLOCKING — authoring.md § "Two instructions may not disagree"

- **Where:** `plugins/agentic-core/agents/reviewer.md:51-52` against
  `reviewer.md:42-46`; context `protocol/gates.md:46-53`, which the reviewer
  reads (reviewer.md:19).
- **Claim:** item 2 ends "a criterion that is not a test target owes no test:
  item 1 is its acceptance." With no design plan, the targets are only those
  the test lane named in its `handoff` (:49-50). Item 1 grades an AC `GAP` when
  it is "missing or partial", and gates.md § 2 names the case: an AC reading
  "a regression test exists that fails if X regresses".
- **Why it matters:** no design plan, an AC that demands a test, and a test
  lane that picked by core's list (which does not name such a criterion, see
  F3) and so wrote none. Item 2 says that criterion owes no test; item 1 grades
  it `GAP`, which is a `FAIL`. The reviewer picks one, silently.
- **What would satisfy it:** either the core edit of F3, so such a criterion is
  a target by core § 2 and item 2's exemption no longer covers it; or reword
  :51-52 to "a criterion that is not a test target, and does not itself ask
  for a test, owes no test". Either way item 2 must say which cases its
  exemption covers.

## Answers

**F1 — closed.** tech-lead.md:134-136: "**6. Coverage adequacy.** Every test
target has a test, and each test checks the *contract* rather than the
implementation." No scoped file still carries "Not whether tests exist".
The new first bullet at :138-139 also closes slot 01 risk 4.

**F2 — closed.** reviewer.md:47-52 names one source per case: the design
plan's `test_targets` when the inputs carry one, else the test lane's
`handoff`, which is core PROTOCOL.md:127-129. The old-style-plan sentence is
gone, and "any other test the story's plan names is not owed" settles the
old-style story either way.

**Can a reviewer reading only PROTOCOL.md and reviewer.md tell which tests are
owed?** Design plan in inputs: yes, reviewer.md:48-49. No design plan: yes for
the list itself (reviewer.md:49-50, PROTOCOL.md:128-129), but no for a
criterion that itself asks for a test: reviewer.md:51-52 and :42-46 direct
opposite outcomes, see F4.

**Do the integration review and the acceptance review judge against the same
list in every case?** Yes. tech-lead.md:138-139 ("the ones the plan lists.
With no plan, ... the lane that wrote the tests named in its `handoff`") and
reviewer.md:48-50 name the same two sources, and orchestrator.md:831-832 gives
each gate that source as an `inputs` path. The lists agree; F3 is about what
the tech lead puts on the list, not about which list the gates read. The
unqualified "the plan" at :138 is a `risks` bullet.

## Checks passed

- **Frontmatter:** `claude plugin validate plugins/agentic-core` passed; its
  only output was a missing LICENSE and icon for the plugin directory, which
  are not frontmatter. No `model:`, `effort:` or `tools:` line changed.
- **tech-lead.md:73-79 "that plan"** reads correctly; slot 01's "that table"
  wording is gone.
- **orchestrator.md:831-832**, the new gate-inputs bullet, agrees with core
  PROTOCOL.md:127-129 and with both gates; one fact, a dispatcher rule, in the
  dispatcher's file.
- **Against unchanged text:** gates.md:21 (reviewer judges acceptance),
  gates.md:46-53, producer.md:336-348, test-engineer.md:68-76 and SKILL.md:132-135
  were read against the fixes. The only conflict found is F3/F4.
- **Layer and one home:** no repo, framework or tool is named in the new text;
  every new line cites core § 2, except tech-lead.md:78-79's last sentence (F3).
