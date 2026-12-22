WORK ORDER 2026-12-22-doubt-defaults-as-tests/02
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-doubt-defaults-as-tests
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-doubt-defaults-as-tests\02-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.38 edit, after the fix to finding F1 of slot 01, satisfies the authoring rules.

scope:
  - plugins/agentic-core/skills/orchestrate-feature/SKILL.md
  - plugins/agentic-core/skills/grill-plan/SKILL.md

inputs:
  - C:\projects\investments\.agentic\runs\2026-12-22-doubt-defaults-as-tests\01-protocol-lint.md   § F1
  - C:\projects\investments\.agentic\runs\2026-12-22-doubt-defaults-as-tests\01-order.md   its definition_of_done and non_goals, which hold for this slot too
  - C:\projects\investments\.agentic\plugins\agentic-core\skills\grill-plan\SKILL.md   § 2 Sort every node, § 3, § 4
  - C:\projects\investments\.agentic\protocol\authoring.md   § Two instructions may not disagree

definition_of_done:
  - F1: the fix is the paragraph added to grill-plan § 2 after the assumed-list sentence. The verdict says whether it decides both cases of F1's table: a placement whose artifact cites only the path of the file it lands in, and a new dependency given with no source.
  - F1: the verdict says whether the paragraph agrees with every row of the table above it, the repo-doc row included, and with § 3 and § 4.
  - The fix does not copy slot 01's example wording, on purpose: that wording sends every node in a human-decision class to the human unless `decisions.md` or a repo doc settles it, which asks more than the sentence the edit replaced did. The paragraph keeps a cited path or test result able to settle such a node when it answers the decision itself. The verdict says whether that leaves any node of F1's table without a stated winner.
  - The verdict says whether the fix introduced a new disagreement in either skill.
  - Every other question of 01-order.md was answered in slot 01 and is not asked again, unless the fix changed its answer.
  - The whole edit is: `git -C C:\projects\investments\.agentic diff -- plugins/agentic-core/skills`.
  - The report names both files by their repo-relative paths in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - The non_goals of 01-order.md hold.
  - Do not judge whether the mid-run re-check of ruled-out phases needs its own default for doubt: slot 01 filed it as a risk, and its checklist line already names the test (a clause that turned true).

verification:  claude plugin validate plugins/agentic-core
