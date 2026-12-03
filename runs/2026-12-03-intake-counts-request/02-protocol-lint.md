REPORT 2026-12-03-intake-counts-request/02
status:      DONE
verdict:     PASS
changed:
  - none
verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, 0 parse errors. Re-linted protocol/orchestrator.md and plugins/agentic-core/skills/orchestrate-feature/SKILL.md against protocol/authoring.md. F1 fixed; 0 new findings. 0 premises UNVERIFIED.
contract_notes:
  - none
pack_corrections:
  - none
handoff:
  - F1 fixed — orchestrator.md:50 now derives from "the Phases table, plus any dispatch the request orders", :505-506 from Phases "and of the request", and :521 says the dispatch "is no `## Phases` row"
skill_calls:
  - none
risks:
  - none

## Orchestrator brief
Verdict PASS: 01 § F1 is fixed, and the changed lines add no new contradiction.
- § Fix — F1 judged against its current lines.
- § Checked — example budget lines, the check_report.py parse, and the 01 results carried.

## Fix
- protocol/orchestrator.md:50: `budget: <n> — <the derivation: the Phases table, plus any dispatch the request orders>`. The template now names both sources.
- protocol/orchestrator.md:505-506: "the budget falls out of it and of the request". The opening line now agrees with the new paragraph.
- protocol/orchestrator.md:519-523: "It is no `## Phases` row, and it still belongs in the intake number". The overloaded word "triggered" is gone, so the paragraph states its own case and no longer leans on the Phases vocabulary.
- SKILL.md:99-100 ("from the triggered rows and from any dispatch the request itself orders (§ 3)") agrees with all three. F1 is fixed.

## Checked
- **Example line orchestrator.md:509** (`budget: 7 — 5 triggered phases (build is 3 lanes) + 2 gates`). A run with no requested dispatch is still a valid instance of the widened template, so there is no contradiction.
- **check_report.py.** `_leading_int` (check_report.py:1466-1471) reads only the leading integer of `budget:`, and the derivation text is free. The template wording does not matter to it, and ledger.py uses the same helper.
- **orchestrator.md:543, "A budget is derived from which triggers actually fired"** (unchanged). This is the rationale for falsifiability, not a derivation instruction. A dispatch the request names is equally evidence fixed at intake, and :50, :505 and :519 are the instructions. No action differs, so this is not a finding.
- **Carried from 01, untouched by the new diff:** layer and home; "Derive it, do not pad it"; the ceiling; re-plans; SKILL.md intake step 5 and "Before a dispatch"; grill-plan; style.
- Anchor: authoring.md, which is not under edit. Neither scoped file has frontmatter, so rules 3, 4 and 7 do not apply.
