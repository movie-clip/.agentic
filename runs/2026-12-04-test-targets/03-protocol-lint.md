REPORT 2026-12-04-test-targets/03
status:      DONE
verdict:     PASS
changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, no frontmatter error; F3 and F4 closed; 0 BLOCKING, 0 SHOULD_FIX; 0 UNVERIFIED. Anchor: protocol/authoring.md. Scope: PROTOCOL.md, protocol/orchestrator.md, plugins/agentic-core/agents/producer.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/reviewer.md, plugins/agentic-core/agents/test-engineer.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F3 closed: tech-lead.md:73-78 no longer defines its own target class; the case lives once, at PROTOCOL.md:124-126, and Mode B :140 and :141 now agree with it. see § Answers
  - F4 closed: by core PROTOCOL.md:125-126 a criterion that asks for a test is a test target, so reviewer.md:51-52's exemption no longer covers it, and item 1 (:42-46) and item 2 reach FAIL together. see § Answers
  - Q wording AC asking for a test, all four lanes agree: yes, from PROTOCOL.md:124-126 plus tech-lead.md:73-78 and :137-142, test-engineer.md:68-76, reviewer.md:42-52. see § Answers
  - Slot 02 risks 1 and 2 closed: reviewer.md:3 now reads "verifies the test targets have their tests"; tech-lead.md:137 reads "the design plan" both times.

skill_calls:
  - none

risks:
  - With no design plan, test-engineer.md has no step to read the story, so a test lane whose order omits `story:` cannot see a criterion that asks for a test; reviewer.md item 1 then grades it GAP. An input gap, not a contradiction.
  - PROTOCOL.md:130 says the lane "picks them by this list", and the criterion case sits in the paragraph after the bullets (:125-126); I read "this list" as the whole section, as test-engineer.md:69 "by core § 2" does.
  - Slot 01 risk 5 stands: orchestrator.md:828-832 restates core PROTOCOL.md:128-130 with a cite; accepted on the same precedent as slots 01 and 02.

## Orchestrator brief
Verdict PASS. Slot 02's F3 and F4 are closed by the one core edit at PROTOCOL.md:124-126 and the deleted tech-lead.md sentence; no new finding.
- § Answers: F3, F4, and the four-lane question for a criterion asking for a test of wording, with lines.
- § Checks passed: the fix read against the unchanged text the order named; frontmatter; layer and one-home.
No SHOULD_FIX findings.

## Answers

**F3 — closed.** tech-lead.md Mode A item 7 (:73-78) now reads only "Take the
behaviours the story's test plan names ... With no story, pick them by the
core's list", plus the old-style-story clause; "A criterion that itself asks
for a test is a test target" is gone from every scoped file. Core
PROTOCOL.md:124-126 holds the case once: "Wording, markup order, style text,
and config or source text are not test targets. Two cases win over that: a
project guardrail fences them, or an acceptance criterion itself asks for the
test." In Mode B, :140 ("A test target with no test is `BLOCKING`") and :141
("A new test of something core § 2 says is not a test target" is a removal
`SHOULD_FIX`) no longer pull apart: core § 2 says such a test is of a target,
so :141 does not reach it.

**F4 — closed.** Slot 02 named the core edit as one way to satisfy it. With
it, a criterion that asks for a test is a test target by core § 2, which
reviewer.md item 2 cites in its heading (:47). Item 2's exemption ("a
criterion that is not a test target owes no test", :51-52) therefore does not
cover it. If the test is missing, item 2 (target without a test) and item 1
(:42-46, the AC is `GAP`) both yield `FAIL`; if present and it would fail on
the behaviour breaking, both pass. The two items no longer direct different
outcomes. gates.md:46-53 asks the same thing item 2's "one that would fail if
the behaviour broke" asks; no conflict.

**For an acceptance criterion that itself asks for a test of wording, do all
four lanes reach the same answer from PROTOCOL.md and their own file? Yes.**

| Lane | Reads | Answer |
|---|---|---|
| tech-lead DESIGN | PROTOCOL.md:125-126; tech-lead.md:73-78 takes the behaviours the story's plan names, and producer.md:338 has the plan name core § 2's targets | a test target, listed in `test_targets` |
| test lane | the order's `definition_of_done` (orchestrator.md:828-830), or with no design plan core § 2 (test-engineer.md:68-69); :75 forbids only non-targets | writes it |
| tech-lead INTEGRATION | tech-lead.md:137-142 against core § 2 | owed; missing is `BLOCKING`; not a removal `SHOULD_FIX` |
| reviewer | reviewer.md:47-52 against core § 2, and item 1 :42-46 | owed; missing is `FAIL` by item 2 and `GAP` by item 1 |

"Two cases win over that" (PROTOCOL.md:125) reads as "in these cases they are
test targets", not merely "not excluded": the sentence it overrides is "are not
test targets", and the guardrail case it pairs with is already a target by the
first bullet (:118). So the reading is the same in every lane. The "this list"
wording at :130 is noted in `risks`, not filed: test-engineer.md:69 tells that
lane to pick "by core § 2", the whole section, so no lane reading both is
directed two ways.

## Checks passed

- **Frontmatter:** `claude plugin validate plugins/agentic-core` printed
  "Validation passed"; its only other output was a missing LICENSE and icon for
  the plugin directory, which are not frontmatter. No `model:`, `effort:` or
  `tools:` line changed in the diff; all four agent files read `model:` and
  `effort:` matching authoring.md's tables (tech-lead and reviewer opus/medium,
  test-engineer sonnet/high).
- **Against unchanged text, as the order named:** reviewer.md items 1 and 2
  (:42-52), tech-lead.md Mode A item 7 (:73-78) and Mode B item 6 (:133-142),
  test-engineer.md:75-76, gates.md:46-53. No pair directs different actions.
  Also read: producer.md:336-348, orchestrator.md:828-832 and :940-942,
  SKILL.md:132-135.
- **Layer and one home:** the criterion case now appears only in core § 2; no
  scoped file names a repo, framework or tool in the new text; each agent-file
  line about targets cites core § 2.
- **Rule 8:** the new core sentences each carry one fact; no provenance in the
  edit.
