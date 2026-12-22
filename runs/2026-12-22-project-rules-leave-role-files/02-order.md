WORK ORDER 2026-12-22-project-rules-leave-role-files/02
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-project-rules-leave-role-files
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-project-rules-leave-role-files\02-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.36 edit, after the fixes to findings F-1 and F-2 of slot 01, satisfies the authoring rules.

scope:
  - plugins/agentic-core/agents/quantitative-researcher.md
  - plugins/agentic-core/agents/reviewer.md
  - plugins/agentic-core/agents/producer.md

inputs:
  - C:\projects\investments\.agentic\runs\2026-12-22-project-rules-leave-role-files\01-protocol-lint.md   § F-1, § F-2
  - C:\projects\investments\.agentic\runs\2026-12-22-project-rules-leave-role-files\01-order.md   its definition_of_done and non_goals, which hold for this slot too
  - C:\projects\investments\.agentic\protocol\authoring.md   § The four-layer split, § Two instructions may not disagree
  - C:\projects\investments\tradingview\agentic\capabilities\quant.md   the sections F-1 cites
  - C:\projects\investments\portfolio\agentic\capabilities\quant.md   § Sources of truth

definition_of_done:
  - F-1: the verdict says whether quantitative-researcher.md, as it is on disk now, still directs an action that disagrees with `tradingview`'s quant pack, at the lines F-1 named and anywhere else "the methodology doc" appears. The fix is the paragraph added after "Then read the document your pack names".
  - F-1: the verdict says whether that paragraph changes what the lane does in `portfolio`, whose pack does name a methodology doc.
  - F-2: the verdict says whether producer.md still carries a path, framework or convention of a specific repo, at the line F-2 named or elsewhere.
  - The verdict says whether either fix introduced a new disagreement, and whether the frontmatter of all three files still parses.
  - Every other question of 01-order.md was answered in slot 01 and is not asked again, unless a fix changed its answer.
  - The whole edit is: `git -C C:\projects\investments\.agentic diff -- plugins/agentic-core/agents`.
  - The report names every file in scope by its repo-relative path in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - The non_goals of 01-order.md hold.
  - Do not judge whether the other projects that bind `reviewer` should list acceptance spot checks: slot 01 filed that for the owner.

verification:  claude plugin validate plugins/agentic-core
