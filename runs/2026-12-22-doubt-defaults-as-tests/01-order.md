WORK ORDER 2026-12-22-doubt-defaults-as-tests/01
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-doubt-defaults-as-tests
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-doubt-defaults-as-tests\01-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.38 edit to two skills satisfies the authoring rules, and whether each of its three rewordings keeps the default it replaces while tying it to something the orchestrator can check.

scope:
  - plugins/agentic-core/skills/orchestrate-feature/SKILL.md
  - plugins/agentic-core/skills/grill-plan/SKILL.md

inputs:
  - C:\projects\investments\.agentic\protocol\orchestrator.md   § 2 "A phase that does not fire is recorded, not skipped" and "A phase is ruled out by its trigger, not by your having done it"
  - C:\projects\investments\.agentic\plugins\agentic-core\skills\orchestrate-feature\SKILL.md   Intake step 5, § Phase notes
  - C:\projects\investments\.agentic\plugins\agentic-core\skills\grill-plan\SKILL.md   § 2 Sort every node, § 4
  - C:\projects\investments\.agentic\protocol\authoring.md   § One rule, one home (a skill is not a fifth place to put a rule), § Two instructions may not disagree

definition_of_done:
  - The edit is judged against every rule of authoring.md that applies. The edit is: `git -C C:\projects\investments\.agentic diff -- plugins/agentic-core/skills` (two files, three hunks).
  - orchestrate-feature, Intake step 5: "If you find yourself arguing with a clause, it fired" became a test — a `not triggered` verdict names the fact about the request that makes its clause false, and a row with no such fact is `pending`. The verdict says whether a request the old sentence would have fired a phase for can now be recorded `not triggered` without such a fact, and whether the new sentence agrees with orchestrator.md § 2.
  - orchestrate-feature, § Phase notes, framing: "If you are unsure whether framing fires, it fires" is removed. The verdict says whether step 5's test now covers the same case for the framing row, or whether a default was lost.
  - grill-plan § 2: "When you are unsure whether a node is a human decision or anything else, it is a human decision" became "a node goes to the assumed list only when every test in its row holds; a node that fails one and fits no other row is a human decision". The verdict says whether any node the old sentence sent to the human can now reach the assumed list, a lane or nowhere, and whether the new sentence agrees with the table above it.
  - The verdict says whether any of the three new sentences restates a rule of orchestrator.md that the skill should cite instead (authoring.md § One rule, one home), and whether either skill now disagrees with itself or with the other.
  - The report names both files by their repo-relative paths in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - Do not judge the list of human-decision classes in grill-plan § 2 or whether the human is asked too often: ROADMAP 4a, the owner's ruling.
  - Do not judge whether the orchestrator should do small edits itself: ROADMAP 4k.
  - Do not judge lines the diff does not touch, except where one disagrees with a line the diff adds.

verification:  claude plugin validate plugins/agentic-core
