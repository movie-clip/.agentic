REPORT 2026-12-03-lanes-remove/01
status:      DONE
verdict:     FAIL
changed:
  - none
verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, 0 parse errors (directory-profile LICENSE/icon notes only). Linted PROTOCOL.md, protocol/orchestrator.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md, plugins/agentic-core/agents/tech-lead.md, plugins/agentic-core/agents/reviewer.md against protocol/authoring.md. 2 BLOCKING (rule 9), 1 SHOULD_FIX (rule 8). Can a lane tell what it may and may never remove: no, PROTOCOL.md:221. 4 premises UNVERIFIED.
contract_notes:
  - none
pack_corrections:
  - none
handoff:
  - BLOCKING F1 (rule 9) PROTOCOL.md:221-224 — "Remove only what this run created" and "Never remove data ... the project keeps" contradict § "Removing and renaming files" for a pre-existing repo file in scope; see § F1
  - BLOCKING F2 (rules 9, 2) plugins/agentic-core/skills/orchestrate-feature/SKILL.md:25 — "A `git rm` or `git mv` goes to the human" contradicts orchestrator.md:834-836 and PROTOCOL.md:207; see § F2
  - SHOULD_FIX F3 (rule 8) plugins/agentic-core/agents/tech-lead.md:91-92 — cites "Leave nothing behind" for removing a file; file removal is § "Removing and renaming files"; see § F3
skill_calls:
  - none
risks:
  - UNVERIFIED: that `git add <removed path>` stages a deletion, which orchestrator.md § 8's staging clause relies on in place of `git rm`; not run.
  - UNVERIFIED: that no bound repo's .claude/settings.json denies the Bash removal command a lane would use; core § 3 now assumes Bash suffices.
  - UNVERIFIED: that check_report.py and ledger.py accept a new Open kind `leftover`; check_report.py checks only the state column, which I read, not the kind.
  - UNVERIFIED: that `producer` (STORY), `engineer` and `test-engineer` are the only lanes with Bash that edit the repo; read from their tools: lines, not from each pack.
  - "The run does not close while one is open" (orchestrator.md:306) has no mechanical check: a `leftover` row marked CARRIED passes check_report.py; only the SKILL.md:247 checklist line catches it.
  - Edge, not filed: orchestrator.md:918 "Stage the paths the lanes' artifacts name" could be read to include a `leftover:` path named in handoff, committing a scratch file in the repo.

## Orchestrator brief
Verdict FAIL on two rule-9 contradictions; one SHOULD_FIX.
- § F1 — PROTOCOL.md "Leave nothing behind" bullets read as forbidding the in-scope repo removal the section above grants. Fix in PROTOCOL.md.
- § F2 — orchestrate-feature SKILL.md:25 still hands `git rm`/`git mv` to the human. Fix in SKILL.md.
- § F3 — tech-lead.md cites the wrong core § 3 subsection. SHOULD_FIX, Open row.
- § Removal question — the definition_of_done answer, with the line that fails.
- § Passed — what was checked and held.

## F1
Rule: authoring.md § "Two instructions may not disagree" — "A rule and its exception are one fact. Splitting them into separate bullets is fine only when each bullet still says which cases it covers."

Where: PROTOCOL.md:221-224.

- PROTOCOL.md:199 grants: "Remove or rename a repo file only where your order's `scope` covers the path and the work needs it", with the example of removing a pre-existing `docs/product/stories/US-24.12-<old>.md`.
- PROTOCOL.md:221 then says, without a qualifier: "Remove only what this run created, by its exact name: your own, or a leftover your order names." The old story file was not created by this run. A `producer` STORY order renaming it reads "yes" at line 199 and "no" at line 221.
- PROTOCOL.md:223 "Never remove data or a service the project keeps between runs" has the same problem: a tracked repo file is data the project keeps between runs.

The section intro (line 215) frames the scope as "what you create", but the bullets themselves do not say which cases they cover, so the rule's own split test fails.

What would satisfy it: each bullet names its case. For example, line 221: "Outside a repo path your `scope` covers, remove only what this run created, by its exact name: your own, or a leftover your order names." Line 223: "Never remove data or a service the project keeps between runs, other than a repo file your `scope` covers, or anything that belongs to another checkout." Any wording that makes the in-scope repo file explicitly outside these two bullets satisfies it.

## F2
Rules: authoring.md § "Two instructions may not disagree"; § "One rule, one home" (a skill restates a rule instead of citing it).

Where: plugins/agentic-core/skills/orchestrate-feature/SKILL.md:25, unchanged by the edit: "A `git rm` or `git mv` goes to the human."

It contradicts:
- protocol/orchestrator.md:834-836 (new): "So is a removal a lane names (core § 3): it is never your edit, and never the human's task."
- protocol/orchestrator.md:307 (new): "the removal is never handed to the human."
- PROTOCOL.md:207 (new): "Make no git write for it: no `git rm`, no `git mv`."

The orchestrator reads both files at every run (SKILL.md:12-17). When a lane renames a file, the skill sends a `git rm` to the human, and the extension says removal is never the human's task. Line 25 is also the old § 7 sentence restated in the skill. The edit removed that sentence from § 7, and the skill copy did not follow.

What would satisfy it: delete the sentence at SKILL.md:25, or replace it with a citation, e.g. "A removal a lane names is a work order too (`orchestrator.md` § 7)."

## F3
Rule: authoring.md § "Writing for the reader you actually have" (SHOULD_FIX).

Where: plugins/agentic-core/agents/tech-lead.md:91-92, "Removing a file or a scratch resource is not human setup. It goes to a lane (core § 3, "Leave nothing behind")."

Removing a repo file is § "Removing and renaming files" (PROTOCOL.md:197). "Leave nothing behind" (PROTOCOL.md:213) covers only the scratch resource. A tech-lead that follows the pointer for a file removal finds the wrong rule.

What would satisfy it: cite both subsections, or cite "core § 3" with no subsection name.

## Removal question
Question: can a lane that reads only these files tell what it may remove, and what it may never remove? **No.** For a pre-existing repo file inside `scope`, PROTOCOL.md:199 permits removal and PROTOCOL.md:221 forbids it (§ F1). Everything else answers yes:
- lanes without Bash (`scout`, `docs-engineer`) hand off `remove:` (PROTOCOL.md:209)
- read-only lanes stay read-only (PROTOCOL.md:146-150)
- `reviewer` in CHECK mode removes only its own temp files (reviewer.md:87-88)
- no lane makes a git write (PROTOCOL.md:207, orchestrator.md:861)
- shared data, services, and another checkout's resources are never removed (PROTOCOL.md:223-224)

## Passed
- Parse: `claude plugin validate` passed. Its LICENSE and icon notes belong to the directory profile and are not parse errors.
- Rules 3, 4: tech-lead.md and reviewer.md carry `model: opus`, `effort: medium`, matching the authoring.md rows. Frontmatter unchanged.
- Rule 1: no new repo path, framework or command in an agent file or skill. The story path in the PROTOCOL.md:204 example is a placeholder shape, which matches the one it replaced.
- Rule 2: the removal rule lives in core § 3, and the routing lives in orchestrator.md § 1/§ 7. SKILL.md:144 and :247 cite § 1 and do not restate it. tech-lead.md and reviewer.md cite core § 3.
- Rule 7: `remove:` routing is to "a lane that edits the repo and has `Bash`". The tools: lines confirm Bash on engineer, test-engineer and producer, and its absence on docs-engineer and scout.
- orchestrator.md § 3 stop bullet: the rule and its exception (a stop that asks nothing) are in one bullet. No other file depends on the removed "what each answer starts" (grepped).
- orchestrator.md § 8 staging clause: consistent with "Make no git write" and with the hard limit on `git rm`/`git mv` at line 915.
- SKILL.md:246-247 together: a leftover row is never left CARRIED. This is consistent with orchestrator.md:302-307.
- Anchor: authoring.md, which is not under edit. Unchanged text was checked by grep across PROTOCOL.md, protocol/*.md, all agents and both skills for delete, remove, rename, git rm, git mv, scratch, throwaway, temp, read-only, human_setup and CARRIED.
