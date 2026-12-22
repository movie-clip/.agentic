WORK ORDER 2026-12-22-audit-lint-leftovers/02
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-audit-lint-leftovers
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-audit-lint-leftovers\02-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.39 edit, after the fixes to findings F1 and F2 of slot 01, satisfies the authoring rules.

scope:
  - plugins/agentic-core/agents/tech-lead.md
  - plugins/agentic-core/agents/quantitative-researcher.md
  - plugins/agentic-core/agents/designer.md
  - protocol/authoring.md
  - C:\projects\investments\datoro\agentic\project.md   (the paragraph "Acceptance spot checks" only)
  - C:\projects\investments\datoro\agentic\phases.md   (the `review` paragraph of § "What the gates run" only)

inputs:
  - C:\projects\investments\.agentic\runs\2026-12-22-audit-lint-leftovers\01-protocol-lint.md   § F1, § F2, risks
  - C:\projects\investments\.agentic\runs\2026-12-22-audit-lint-leftovers\01-order.md   its definition_of_done and non_goals, which hold for this slot too
  - C:\projects\investments\.agentic\PROTOCOL.md   § 2, § 6, § 7
  - C:\projects\investments\.agentic\protocol\authoring.md   § Two instructions may not disagree

definition_of_done:
  - F1: the return sentence in tech-lead.md and quantitative-researcher.md no longer says which status a gate returns. It says the judgment goes in `verdict` and never in `status`, and leaves `status` and `verification.result` to core § 7. The fix does not edit core § 7, on purpose: whether a gate whose command printed FAIL is `DONE` is a question between core § 6 and § 7 that this edit did not open and does not settle. The verdict says whether the new sentence disagrees with § 6 or § 7 in any case, the red-command case included.
  - F2: datoro's paragraph now says "on every story". The verdict says whether it agrees with the lines of the same file that say when `review` fires.
  - Slot 01's third risk: datoro's phases.md said `review` has "no repo-specific variation here". That sentence now points at the spot checks. The verdict says whether it agrees with project.md and with reviewer.md item 3.
  - Slot 01's fourth risk: the mode sentence in tech-lead.md, quantitative-researcher.md and designer.md now gives `mode:` first and `lane:` only where `mode:` is empty. The verdict says whether an order that carries both, or only one, still has one reading in each file.
  - The SHOULD_FIX of slot 01, an audit whose only findings are MINOR, is not taken: the sentence it replaces had the same gap, no run has reached a quant audit, and which grades fail an audit is the owner's rule to state. The verdict does not re-judge it.
  - The verdict says whether the fixes introduced a new disagreement in any file in scope.
  - Every other question of 01-order.md was answered in slot 01 and is not asked again, unless a fix changed its answer.
  - The network part of the edit is: `git -C C:\projects\investments\.agentic diff -- protocol plugins/agentic-core/agents`. Both datoro files also hold or sit beside the owner's own uncommitted edits, which are not in scope.
  - The report names every file in scope by its path in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - The non_goals of 01-order.md hold.

verification:  claude plugin validate plugins/agentic-core
