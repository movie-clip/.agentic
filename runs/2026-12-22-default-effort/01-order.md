WORK ORDER 2026-12-22-default-effort/01
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-default-effort
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-default-effort\01-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.34 edit to protocol/authoring.md and plugins/agentic-core/agents/protocol-linter.md satisfies the authoring rules.

scope:
  - protocol/authoring.md
  - plugins/agentic-core/agents/protocol-linter.md

inputs:
  - C:\projects\investments\.agentic\protocol\authoring.md   § Choosing a model for an agent
  - C:\projects\investments\.agentic\plugins\agentic-core\agents\protocol-linter.md   § What you check
  - C:\projects\investments\.agentic\plugins\agentic-core\agents

definition_of_done:
  - The edit is judged against every rule of authoring.md that applies. The edit is: `git -C C:\projects\investments\.agentic diff -- protocol/authoring.md plugins/agentic-core/agents/protocol-linter.md` (one paragraph in authoring.md, one table row in protocol-linter.md).
  - The subject is authoring.md and your own agent file, so the anchor for both is the other nine agent files: the verdict says whether every one of them still has an `effort:` line that matches its row in the effort table of authoring.md, and whether any file still states a default effort.
  - The verdict says whether the two changed passages agree with each other and with the rest of authoring.md § "Effort is the second dial, and it is not the model".
  - Your session loaded protocol-linter.md before this edit. Judge the file as it is on disk now, not as you remember it.
  - The report names both files by their repo-relative paths in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - Do not judge whether `medium` is the right baseline or whether any lane's effort should change: the owner ruled on 2026-12-22 that the tiers stay.
  - Do not judge lines the diff does not touch, except where one disagrees with a line the diff adds. The over-length bullets already in authoring.md are known (TECH-DEBT.md TD-03).
  - Do not look up Claude Code's documentation: the edit removes a claim about the default and makes none.

verification:  claude plugin validate plugins/agentic-core
