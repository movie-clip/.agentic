WORK ORDER 2026-12-22-audit-lint-leftovers/01
lane:        protocol-lint
mode:        —
agentic_root: C:\projects\investments\.agentic
run_dir:     C:\projects\investments\.agentic\runs\2026-12-22-audit-lint-leftovers
report_to:   C:\projects\investments\.agentic\runs\2026-12-22-audit-lint-leftovers\01-protocol-lint.md
story:       NONE
tickets:     NONE

goal:        A verdict on whether the v0.10.39 edit to four network files and one project profile satisfies the authoring rules and agrees with the core.

scope:
  - plugins/agentic-core/agents/tech-lead.md
  - plugins/agentic-core/agents/quantitative-researcher.md
  - plugins/agentic-core/agents/designer.md
  - protocol/authoring.md
  - C:\projects\investments\datoro\agentic\project.md   (the paragraph "Acceptance spot checks" only)

inputs:
  - C:\projects\investments\.agentic\PROTOCOL.md   § 2 (the work order, its `lane:` and `mode:` fields), § 3 (the report head), § 6 (status, verdict, verification.result)
  - C:\projects\investments\.agentic\protocol\gates.md   what each gate returns
  - C:\projects\investments\.agentic\protocol\authoring.md   § Choosing a model for an agent
  - C:\projects\investments\.agentic\scripts\check_report.py   LANES, GATE_LANES, CR_LANES and the status check near line 368
  - C:\projects\investments\.agentic\plugins\agentic-core\agents\reviewer.md   § The verdict, and item 3 of its acceptance checks (the profile's spot checks)
  - C:\projects\investments\datoro\agentic\project.md   § Hard guardrails
  - C:\projects\investments\datoro\agentic\capabilities\frontend.md and testing.md   what they already say about missing data and mocks

definition_of_done:
  - The edit is judged against every rule of authoring.md that applies. The network part is: `git -C C:\projects\investments\.agentic diff -- protocol plugins/agentic-core/agents` (four files). The profile part is the paragraph "Acceptance spot checks" in datoro's project.md; that file also holds the owner's own uncommitted edits, which are not in scope.
  - tech-lead.md § INTEGRATION and quantitative-researcher.md § Findings: the verdict says whether the new return sentence agrees with core § 3 and § 6 and with what `check_report.py` accepts for the `integration` and `quant-audit` lanes, and whether any other line of either file still names a status or a verdict the core does not give that lane.
  - quantitative-researcher.md: the verdict says whether `FAIL` for an audit with findings agrees with gates.md and with what the orchestrator routes on.
  - tech-lead.md, quantitative-researcher.md, designer.md, § "You run in one of two modes": the verdict says whether the lane names given in brackets are the lanes core § 2 and `check_report.py` use for each mode, and whether "in `mode:` or by its `lane:`" disagrees with any text that requires `mode:`.
  - authoring.md: the verdict says whether the reason added to `Never fable` contradicts anything in § "Choosing a model for an agent" or in protocol-linter.md rule 3. Whether the reason is the owner's is not for the lint.
  - datoro project.md: the verdict says whether the two checks restate guardrail 5 and the packs without contradicting them, whether reviewer.md item 3 will find them where they sit, and whether either instructs a tool or an artifact the `review` lane lacks in datoro.
  - The report names every file in scope by its path in `verification.detail`.

non_goals:
  - Do not edit any file but your report.
  - Do not judge lines the diff does not touch, except where one disagrees with a line the diff adds.
  - Do not judge the rest of datoro's profile or packs.
  - Do not judge `scripts/check_report.py`: its one changed line is a comment, and scripts are gated by their tests.

verification:  claude plugin validate plugins/agentic-core
