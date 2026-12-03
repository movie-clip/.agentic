REPORT 2026-12-03-lanes-remove/02
status:      DONE
verdict:     PASS
changed:
  - none
verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, 0 parse errors. Re-linted PROTOCOL.md, protocol/orchestrator.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/reviewer.md against protocol/authoring.md. F1, F2, F3 fixed; 0 new findings. Removal question: yes. 2 premises UNVERIFIED.
contract_notes:
  - none
pack_corrections:
  - none
handoff:
  - F1 fixed — PROTOCOL.md:221 now opens "Beyond the repo files your `scope` covers", and :223 names a database, a volume or a service; neither still reaches an in-scope repo file
  - F2 fixed — orchestrate-feature SKILL.md:25 now reads "a removal a lane names included (`orchestrator.md` § 7)", which agrees with orchestrator.md:834-836 and PROTOCOL.md:207
  - F3 fixed — tech-lead.md:91-92 now cites "core § 3", which covers both the file-removal and the scratch-resource subsections
skill_calls:
  - none
risks:
  - UNVERIFIED: that no bound repo's .claude/settings.json denies the Bash removal command a lane would use; core § 3 assumes Bash suffices.
  - UNVERIFIED: that check_report.py accepts an Open row of kind `leftover` at close-out; the coordinator reports ledger.py accepted one, and check_report.py checks only the state column.
  - "The run does not close while one is open" (orchestrator.md:306) has no mechanical check: a `leftover` row marked CARRIED passes check_report.py; only SKILL.md:247 catches it. Carried from 01.
  - README.md is now in the working-tree diff and outside this order's scope, so it is unlinted here; it is human-facing like ARCHITECTURE.md.

## Orchestrator brief
Verdict PASS: all three 01 findings fixed, no new contradiction.
- § Fixes — each 01 finding, judged against its current line.
- § Removal question — answered yes, with the line per case.
- § Carried — 01 results kept because the diff did not touch them.

## Fixes
- F1 (01 § F1). PROTOCOL.md:221-222: "Beyond the repo files your `scope` covers, remove only what this run created…". The case boundary is now stated in the bullet itself, so it no longer contradicts line 199. Line 223: "Never remove a database, a volume or a service the project keeps between runs…". The never-list no longer reads as covering a tracked repo file. Fixed.
- F2 (01 § F2). SKILL.md:24-25: "Every other edit, however small, is a work order, a removal a lane names included (`orchestrator.md` § 7)." This is a citation, not a restatement, and it agrees with orchestrator.md:834-836. Grep finds no other `git rm`/`git mv` routed to the human. Fixed.
- F3 (01 § F3). tech-lead.md:91-92: "(core § 3)". Fixed.
- New contradictions in the changed lines: none. Line 221's scope qualifier still requires line 199's "the work needs it", and the two lines do not direct different actions.

## Removal question
Can a lane that reads only these files tell what it may remove, and what it may never remove? **Yes.**
- A repo file in `scope` that the work needs: remove it in the working tree and list it in `changed` (PROTOCOL.md:199-200).
- What it created and does not list in `changed`: it removes this before reporting, unless a later step needs it, in which case it lists a `leftover` (PROTOCOL.md:215-220).
- A leftover its order names: it may remove it (PROTOCOL.md:221-222).
- It never removes a project's database, volume or service, or anything belonging to another checkout (PROTOCOL.md:223-224).
- It makes no git write (PROTOCOL.md:207).
- With no `Bash`, it hands the file off as `remove:` (PROTOCOL.md:209).
- Read-only lanes stay read-only (PROTOCOL.md:146-150). `reviewer` in CHECK mode removes only its own scratch files (reviewer.md:87-88).

## Carried
- orchestrator.md and reviewer.md are unchanged since 01. Their 01 results hold: the § 1 leftover paragraph, the § 3 stop bullet, the § 7 removal sentence, the § 8 staging clause, and the CHECK scratch line.
- The new SKILL.md checklist lines :144, :247 and :266 are unchanged since 01 and still cite rather than restate.
- Frontmatter in tech-lead.md and reviewer.md is unchanged: `model: opus`, `effort: medium`, matching the authoring.md rows.
- The 01 premise on `git add` staging a deletion is resolved by the coordinator's scratch-repo check (status shows `D`), so it is dropped from risks.
- Anchor: authoring.md, which is not under edit.
