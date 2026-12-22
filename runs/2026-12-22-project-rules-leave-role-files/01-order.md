WORK ORDER 2026-12-22-project-rules-leave-role-files/01
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-project-rules-leave-role-files
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-project-rules-leave-role-files\01-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.36 edit to three agent files satisfies the authoring rules, and whether every project rule it removes from a role file still reaches the lane in the two projects that bind that lane.

scope:
  - plugins/agentic-core/agents/quantitative-researcher.md
  - plugins/agentic-core/agents/reviewer.md
  - plugins/agentic-core/agents/producer.md

inputs:
  - C:\projects\investments\.agentic\protocol\authoring.md   § The four-layer split, § One rule, one home, § Two instructions may not disagree
  - C:\projects\investments\portfolio\agentic\project.md   § Hard guardrails (it gains "Acceptance spot checks" in this change; uncommitted in that repo)
  - C:\projects\investments\portfolio\agentic\capabilities\quant.md   § Sources of truth, § The truth classes, § Definition of done for this lane
  - C:\projects\investments\portfolio\agentic\capabilities\product.md   the placement and precedent sections
  - C:\projects\investments\tradingview\agentic\capabilities\quant.md   its index and always-read sections
  - C:\projects\investments\tradingview\agentic\project.md   its guardrails

definition_of_done:
  - The edit is judged against every rule of authoring.md that applies. The edit is: `git -C C:\projects\investments\.agentic diff -- plugins/agentic-core/agents` (three files).
  - For each line the diff removes from a role file, the verdict says where the same rule now reaches the lane in `portfolio`: the methodology doc as the specification, the ceiling on synthetic history, the distinction between withheld and unavailable, the three acceptance spot checks, and precedent-driven placement. A rule that reaches the lane nowhere is a finding.
  - The verdict says whether quantitative-researcher.md and reviewer.md now read correctly for `tradingview`, which binds the quant lane, has no methodology doc at that path and lists no acceptance spot checks.
  - The verdict says whether any path, framework or convention of a specific repo is left in the three files, and names each one with its line. The lane's own craft (financial mathematics, a methodology doc as a kind of document, trust classes "where the project defines" them) is not a repo's convention.
  - The verdict says whether the reviewer's new item 3 and the `description:` lines of reviewer.md and quantitative-researcher.md agree with the rest of each file, and whether the frontmatter of all three files still parses.
  - The report names every file in scope by its repo-relative path in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - Do not lint `portfolio`'s or `tradingview`'s profile and packs as such: they are inputs here, read only to answer where a removed rule now lives. A profile edit owes no protocol-lint (authoring.md § Adding a project).
  - Do not judge lines the diff does not touch, except where one disagrees with a line the diff adds, or carries a repo's path, framework or convention.
  - Do not judge the `status: CHANGES_REQUESTED` lines in quantitative-researcher.md: filed by the lint of v0.10.35, not part of this change.

verification:  claude plugin validate plugins/agentic-core
