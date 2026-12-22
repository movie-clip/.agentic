REPORT 2026-12-22-orders-as-files/01
status:      DONE
verdict:     FAIL

changed:
  - runs/2026-12-22-orders-as-files/01-protocol-lint.md — this lint report

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    Validation passed, exit 0. Judged protocol/orchestrator.md (v0.10.33 diff). Anchor: authoring.md, against PROTOCOL.md, protocol/*.md and all 3 SKILL.md. 1 BLOCKING (rule 9), 0 SHOULD_FIX, 0 UNVERIFIED premises.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING, authoring.md § "Two instructions may not disagree": the closed list at protocol/orchestrator.md:874-878 omits `tracker.md`, which :1011 and SKILL.md:226 tell the same reader to write. Satisfied by adding `tracker.md` (§ 8) to the list. see § Finding 1
  - The two new § 6 bullets (protocol/orchestrator.md:828-831) pass every applicable rule: no disagreement and no second home found. see § What passed

skill_calls:
  - none

risks:
  - No lane is told that dispatch text outside the order file does not bind. A lane sent a branch or fence only there will probably obey it; protocol/orchestrator.md:830 binds the writer alone. Left out of the core on purpose, per the order.
  - The run-dir tree at protocol/orchestrator.md:23-36 shows neither `<nn>-order.md` nor `00-requirement.md`. It already omits `<nn>-head.txt` and does not claim to be complete, so this is not a finding.
  - Three `los-tres/client-wt2` runs hold a `00-issue*.md` file, a name the new § 7 list does not cover. Whether those files are the same thing as `00-requirement.md` was not checked.
  - The validator also prints a missing LICENSE and a missing icon for the plugin directory. Neither changes its result, and both are outside `scope`.

## Orchestrator brief
- FAIL on one BLOCKING finding; the main session fixes it (authoring.md § "Linting a network edit", step 3), then one re-lint.
- § Finding 1: the § 7 list says "Only" and leaves out `tracker.md`. The fix is one list entry.
- § What passed: the § 6 bullets and the other § 7 entries, with what each was compared against.

## Finding 1

**Rule:** authoring.md § "Two instructions may not disagree". Rule 9, BLOCKING.

**Where:** protocol/orchestrator.md:874-882, the sentence this edit rewrites.

- :874 "**What the main session writes.** Only the run dir:", then a list of
  named files that does not include `tracker.md`.
- :879 "Every other edit to the bound repo or the network is a work order."
- :1011 (§ 8) "**`tracker.md`** is the run's record of what it touched on the
  tracker". :34 (§ 1) lists it in the run dir.
- plugins/agentic-core/skills/orchestrate-feature/SKILL.md:226 "Write each
  identifier into `tracker.md` as it is created."
- SKILL.md:22-23 "you write only the run dir (`orchestrator.md` § 7 lists the
  files)". This treats the § 7 list as the complete one.

**Why it matters:** in a tracked run, § 7 read literally makes `tracker.md` a
work order, while § 8 and the skill make it the main session's own write. The
next paragraph, "Git and tracker writes" (:883), reads as writes to the host,
not as a file in the run dir, so it does not settle the point.

**Weight:** the omission is older than this edit. It is judged because the edit
rewrites the list to match what is really written, and the order asks about that
list. It has not stopped the file being written: `tracker.md` is present in 103
run dirs of `los-tres/client`.

**What would satisfy it:** name `tracker.md` (§ 8) in the list at :874-878.

## What passed

| Checked | Against | Result |
|---|---|---|
| :828-829, an order is a file | core § 2; orchestrator.md § 3 (resumed agents), § 4 (`INVALID` retry), § 5; authoring.md § "Linting a network edit"; SKILL.md:117; grill-plan § 3 | agrees; a resumed agent still gets a new slot, so a new order file |
| :830-831, dispatch text binds nothing | the same files | agrees |
| Second home for either bullet | grep of PROTOCOL.md, protocol/, agents/, skills/ for the file name and for dispatch-text wording | none; SKILL.md:117 cites § 6 |
| Placement | authoring.md § "One rule, one home" | only the dispatcher needs them, so `orchestrator.md` is right |
| Bullet length and shape | authoring.md § "Writing for the reader you actually have" | both under 200 characters, no provenance |
| § 7 `<nn>-order.md` and `00-requirement.md` | § 1 `request:`, § 5 relay rule, SKILL.md:87-90 | agree; the ledger still carries the request verbatim |
| Tool premise | scripts/usage.py `ORDER_FILE`, scripts/check_report.py `_is_report` | the file name matches what `usage.py` reads; an order is not taken for a report |

Rules 3 to 6 do not apply: the edit touches no frontmatter, pack or index.
