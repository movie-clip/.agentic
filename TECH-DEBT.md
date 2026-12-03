# Tech debt — `.agentic`

What is wrong or missing in the network **right now**. Each item has an ID;
[`ROADMAP.md`](./ROADMAP.md) schedules them by that ID.

**Rules for this file.**

- Present tense only. When an item is fixed, delete it here and record the
  fix in the commit that fixes it. No "done" rows, no history.
- One item per problem: what is wrong, the evidence, the direction of the fix.
- A gap kept on purpose stays listed, marked **by choice**, with the
  condition that would reopen it.

Last reviewed: 2026-11-20, at v0.10.2. v0.10.0 is tagged as the known-good baseline.

---

## Enforcement — rules that rest on an agent's judgment

| ID | Problem | Evidence | Fix direction |
|---|---|---|---|
| TD-01 | **Technique-skill calls rest on prose.** A pack names the trigger; nothing forces the call. `skill_calls:` makes a skip visible, and only tech-lead INTEGRATION check 7 judges it. | v0.7.14: two lanes wrote past a mandatory bullet in the same run. | Keep the field; measure skip honesty across the next runs before building more. |
| TD-02 | **Nobody checks the tech lead's own `skill_calls:`.** Check 7 reads the reports the tech lead reviews, not the one it writes. | v0.7.14: the tech lead cited the trigger's exact case as precedent and never called the skill. | Give the check to `reviewer`, or to the close-out sweep as a human-read `Open` row. |
| TD-03 | **The authoring gate is judgment, not a check.** Only frontmatter parsing and `model:`/`effort:` are mechanical. Index correctness, bullet length and contradictions are read by an Opus agent. | `2026-09-30-lint-mattpocock-skills`: 7 style FAILs, 1 real contradiction filed as a risk; the 200-char rule blocked in one earlier run and not in another. v0.7.16 made style non-blocking and added rule 9. | Script the countable parts (`check_pack.py`: index ↔ headings, bullet length on added lines). Leave only contradictions and placement to the agent. |
| TD-04 | **A lint `PASS` says nothing about facts.** The linter never opens the bound repo. | Every skill name and path in the mattpocock wiring was unverified at PASS. | `UNVERIFIED:` risks (v0.7.16) make it visible. A fact check stays with the lanes' `pack_corrections`. |
| TD-05 | **Nothing blocks an unlinted network edit — the `Stop` hook only mentions it.** `check_network_edit.py` decides the condition and `network_edit_gate.py` puts it in front of whoever is finishing the session, then releases. Claude Code's own guidance is that a hook is not where a hard deny belongs; `--strict` in a pre-commit hook is. | v0.7.17 built the check after v0.7.16's contradiction sat live for a day. The reminder half shipped; the blocking half did not. | ROADMAP item 5 wires `--strict` as a pre-commit hook. Until then, same shape as TD-14: run it by hand. |
| TD-06 | **A work order's factual claims are unchecked.** `orchestrator.md` § 6 requires each claim to be sourced; nothing verifies it. | The first phase-model run asserted a file that was never in git. | Hard to mechanise. Watch for it in gate findings. |
| TD-07 | **A phase skipped on a false clause may stay skipped.** The clause is on disk; whether anyone re-reads it when it turns true is prose. | — | Watch. |
| TD-08 | **Conditional pack sections rely on the agent choosing to read them.** | — | Covered by the always-read rule in `authoring.md`; TD-03's script would check index shape. |
| TD-09 | **The scope fence is prose.** **By choice.** No recorded breach across ~110 dispatches. | — | Reopen on the first real breach. |
| TD-10 | **`Bash` is a write primitive** for lanes otherwise bounded by having no `Edit`. | — | Reopen with TD-09. |
| TD-31 | **What a lane may remove is prose.** **By choice.** From v0.10.13 a lane with `Bash` removes repo files inside its order's `scope` and whatever the run created (`PROTOCOL.md` § 3). Nothing checks the path it removes. A wrong removal of a tracked file shows in the diff and the pull request; a wrong removal of a database or a volume shows nowhere. | Asked for by the owner on 2026-12-03, after two runs handed them `rm -rf` and `DROP DATABASE` commands. No wrong removal recorded. | Reopen on the first one: a hook that checks a removal against the order's `scope`. |
| TD-32 | **A run can close with a `leftover` row carried.** `orchestrator.md` § 1 forbids it; `check_report.py` accepts any `Open` row marked `CARRIED`. Only the close checklist in `orchestrate-feature` catches it. | Lint `2026-12-03-lanes-remove`, slots 01 and 02, risks. | Reopen on the first one: fail the close-out sweep on an open `leftover` row. |
| TD-37 | **Nothing makes a run read the host's check.** **By choice.** From v0.10.19 `orchestrator.md` § 8 has the orchestrator read the pull request's check at lane returns where the `## Tracker` block names one. `check_report.py` accepts a `gates:` line with or without the entry, so a run that never reads it closes clean. | No run has used the row yet. | Watch the first five `los-tres` runs. Reopen on the first that closes with no `check` entry on `gates:`: have the close-out sweep require one where the block names a check. |
| TD-38 | **A run that continues an existing branch has no rule.** **By choice.** § 8 cuts every run's branch from the remote default branch. From v0.10.19 a pull request can be red after its run closed, and the fix is a new run on that same branch. Only `README.md` § "Two runs at once" describes continuing a branch. | None yet: the owner accepts a red pull request after close for now. | Write the rule after the first one, from what that run needed. |

## Wiring and configuration

| ID | Problem | Evidence | Fix direction |
|---|---|---|---|
| TD-11 | **The entry-point guard rests on two live samples, both in one repo.** `portfolio`, `budget`, `los-tres` and `los-tres-collector` carry the paragraph. In `los-tres` a headless session loaded `orchestrate-feature` first on a bug report without the paragraph, and again on a "Debug this:" request with it, so the paragraph was not shown to be what decides. `portfolio`, `budget` and `los-tres-collector` are untested. | Two `claude -p` sessions in `los-tres`, 2026-11-21, two turns each; `impact` was not checked. `tradingview` and `datoro` enable no competing skill. | Nothing owed. If a session ever opens `diagnosing-bugs` on a request, record it here. Prose is all this can ever be — nothing can intercept the main session's own skill choice. |
| TD-12 | **`frontend-design` is enabled in `portfolio` with no pack guidance.** The frontend lane can call it and nothing says when; it may compete with the mandatory `ui-polish`. | `portfolio/.claude/settings.json`. | Either write the trigger into `frontend.md` or disable it there. |
| TD-13 | **`build-story` is superseded, not deleted.** It still sits in `portfolio/.claude/skills/`, now routing to `orchestrate-feature`. | — | Delete it through a portfolio run (repo file, not network wiring). |
| TD-14 | **Hooks are wired by hand in each bound repo, and unevenly.** They live in each repo's `.claude/settings.json`; an uninstalled hook is silent. The plugin ships no `hooks/hooks.json`, which is where Claude Code's docs say a plugin's hooks belong. | Only `portfolio` wires a `PreToolUse` commit gate; the other repos carry the two report hooks. `test_hooks.py` pins behaviour, not installation. | Ship the report hooks in the plugin, no-op where no `.agentic.json` is found, then remove the per-repo lines by hand. |

## Coverage — built but not exercised

| ID | Problem | Fix direction |
|---|---|---|
| TD-15 | **`datoro` is bound but has never run, and four projects have no run on disk.** `portfolio`, `budget`, `tradingview` and `datoro` hold an empty `runs/`, so every measurement of the network today comes from `los-tres` and `los-tres-collector`. | One small real request in `datoro`. Until another project runs, treat a conclusion drawn from the corpus as a web-app conclusion. |
| TD-16 | **`probe_engine`, `build_snapshot` and `reset_goldens` are tested but unused.** Only `run_tests` and `check_gates` appear in a run. | Keep until a run needs them; drop if still unused after several portfolio runs. |
| TD-18 | **The orchestrator and grill evals are six cases from one project, and the gates have none.** Three intake cases (request → which phases fire) and three grill cases (planning artifact → what reaches the human) are built from real `los-tres` runs through `evals/_fixture/corpus-run.sh`. Baseline at v0.10.2, one run each on 2026-11-20: all six score 1.00 on the graders as they now stand, at $0.30 to $0.65 and one to three minutes a case. Two limits. The grill fixtures lack facts the real stop had, so the grill holds the go behind a fact check where the real run asked it at once. And the judge model split 2 to 1 against a correct reply once, so that grader is now a regex; the other LLM graders have one reading each behind them. Anthropic recommends 20 to 50 cases, judged on the end state, balanced between what should and should not happen. | A fourth case of each kind (ROADMAP 2a, 2b), then gate cases from the recorded FAILs (2c). Before changing `orchestrate-feature`, `orchestrator.md` or `grill-plan`, run `--case "intake-*"` or `--case "grill-*"` with `--scaffold --runs 1`, and again after. |
| TD-19 | **`protocol/orchestrator.md` is 840 lines, read in full at every intake.** With `PROTOCOL.md` (418) and the skill (282) that is about 1,540 lines of rules and rationale before the first dispatch. Anthropic's guidance is the smallest high-signal context, plus examples instead of lists of edge cases. Measured with `wc -l`, 2026-11-20. | Condense to 400 lines or fewer: keep every rule, and move each war story to `ARCHITECTURE.md` or `git log`. Only after TD-18's cases exist, so the cut can be scored. It goes through a `protocol-lint` run. |

## Measurement — what the network cannot say about itself

Counts are from the 24 closed runs in `corpus/` on 2026-11-20
(22 `los-tres`, 2 `los-tres-collector`).

| ID | Problem | Evidence | Fix direction |
|---|---|---|---|
| TD-20 | **The orchestrator's cost is recorded only when asked for.** From v0.10.16 `usage.py` splits the main session's transcript by run and writes `usage-orchestrator.json`, and `run_stats.py` reports it. No hook writes it, so a run has no record until `usage.py` is run over the project's transcript folder. A turn that sends no order and writes no ledger is dropped, so the record is a floor: about a tenth under the whole-session count on the two runs counted by hand. A lane slot is also left unmeasured when its transcript is gone or unreadable. | 2026-12-03, `los-tres`: 121 requests, 25.8M cache-read tokens and a context peak of 302k on an 18-dispatch run, 21% of that run's cache-read; 49 requests and 6.4M on a 6-dispatch run, 53%. Backfill on 2026-11-20: 253 of 272 lane slots measured. | Write the record at session stop if running it by hand gets skipped. Read `measured` in the cost table before trusting a total. |
| TD-21 | **Intake under-estimates two runs in three.** `ledger.py` stamps `intake:` from v0.10.1, so the estimate is on the record beside `spent`; nothing yet acts on the gap. | `run_stats.py`: intake 204, spent 272 (1.33x); 17 of 24 runs re-planned. The usual causes: design split the build into more dispatches than intake assumed, and human follow-ups after close. | From v0.10.15 a dispatch the request itself orders is counted at intake. Consider deriving the build budget after `design`, not at intake. |
| TD-22 | **The grill sends the human about seven active rulings a run.** 264 rulings in 24 runs; 93 passed as assumed and 171 were asked, and the owner reports accepting the recommendation almost every time. `grill-plan` § 2 defaults an unsure node to a human decision. | `decisions.md` across the corpus; owner, 2026-11-20. | Find the decision classes accepted as recommended every time and move those to the assumed list. One class at a time, scored by TD-18's grill cases. |
| TD-23 | **A dispatch is spent to discover the environment is down.** Lanes return `BLOCKED` or `PARTIAL` because Docker or the database is not running, or a permission prompt refused a write. From v0.10.7 a profile may declare a `## Readiness` command and the orchestrator runs it before the first build order (`orchestrator.md` § 3); only `los-tres` declares one. Run `2026-11-21-s2-4-hide` ran it at the build go and it passed; a failing readiness has not been seen. A refused permission prompt is not covered. | `2026-11-16-s5-8-filter-by-car` slots 11 and 12; `2026-11-18-s3-1-admin-feeds` slots 13 and 14. | Confirm `npm run db:up` exits non-zero with Docker stopped; then declare the block in the other projects that need a stack. |
| TD-24 | **The orchestrator has filed its own work as a slot.** One Artifacts row names agent `orchestrator`, mode `inline`, with no head — the failure `orchestrator.md` § 7 describes, recorded rather than hidden. | `2026-11-16-s5-8-filter-by-car` row 23; it is the one run the corpus replay fails. | Watch. A second occurrence makes it a TD-18 case. |
| TD-25 | **Run evidence is saved only by hand.** Runs are gitignored and pruned; `replay_corpus.py --add` copies them into `corpus/`, and nothing prompts for it at close. | — | Run `--add` before pruning. Reopen if a pruned run turns out to be missing. |
| TD-26 | **One bound repo has no CI, and no gate is a required check.** `los-tres` and `los-tres-collector` run `npm run gate` on every pull request. `tradingview` has no workflow. On `los-tres` the `main` ruleset requires the `gate` check and an up-to-date branch. `los-tres-collector` is private on a free plan, where the host offers no branch rules. | `ls <repo>/.github/workflows` and `gh api repos/movie-clip/los-tres/rulesets/<id>`, 2026-11-21. | A workflow in `tradingview` running `pine_check.py`, delivered as a work order there. |
| TD-27 | **The handback gate is live in every bound repo, and watched in one.** Claude Code 2.1.329 ends a subagent on a `SubagentHandback` tool call: the `SubagentStop` payload carries no `last_assistant_message`, and an exit 2 at the stop does not reach the lane. From v0.10.5 `report_head_gate.py` runs on two events: `PreToolUse` with matcher `SubagentHandback` checks the report before it is delivered and can reject it (two holds, then release), and `SubagentStop` records usage and saves the head. From v0.10.6 the plugin ships all three hook entries (`hooks/hooks.json`, through `hooks/run.py`). The launcher skips a script that the repo's own `settings.json` names; since 2026-11-21 no bound repo names one. In run `2026-11-21-s2-4-hide` the orchestrator still wrote all 15 head files itself, over the ones the hook had saved; v0.10.8 tells it to validate a saved head and leave it. | Four `los-tres` runs on the plugin's hooks, 2026-11-20 and 2026-11-21: head and usage files for every slot, two bad handbacks rejected. `budget`, `datoro`, `portfolio`, `tradingview` and `los-tres-collector` have not run since the changeover. | Watch the first run in each of the five (ROADMAP 3a): head files, usage files, and no hook error. Seen 2026-11-21 on v0.10.8: runs `2026-11-21-cr1-flag-seam` and `2026-11-21-pending-name` validated all 10 saved heads and wrote none. |
| TD-28 | **The model check reads history against today's agent files, and rejects a recorded escalation.** `check_report.py` `check_models` compares every Artifacts row's model cell to the agent file as it is now. After the model ruling of 2026-11-22 (v0.10.10: `engineer` and `reviewer` to Opus), 22 of the 24 corpus runs report a mismatch that is true history, and the baseline was re-recorded with them failing. The same comparison is exact, so a row written `opus↑` or `opus/high↑`, as `orchestrator.md` § 1 tells the orchestrator to write an escalation, is reported too. | `replay_corpus.py` before the re-record: 68 new lines, all the model line for `engineer` or `reviewer`. A four-row test ledger, 2026-11-22: `opus` passes, the three `↑` spellings each fail. No recorded run has escalated. | Compare only when the ledger's `network:` equals the current plugin version, and read the model as the text before `/` or `↑`. A few lines and two tests; needs the owner's go. |
| TD-29 | **A second run needs a hand-made checkout.** **By choice.** `claude --worktree` and agent view put the checkout under `.claude/worktrees/<name>`, where the committed relative `agenticRoot` no longer resolves for the skill's bind step. Run dirs are git-ignored, so they are deleted with a removed worktree. `agentic/runs/` is per checkout, so intake's list of unfinished runs and a plain `run_stats.py` call see one checkout. | Read of `hooks/run.py`, the skill's bind step and the Claude Code worktree docs, 2026-12-02; not run. One parallel pair on record (2026-11-21, two sibling checkouts). | Sibling worktrees at the same depth (`README.md` § Two runs at once). Reopen when the owner wants agent view: bind from the main checkout and keep runs there. |
| TD-33 | **A lint run reaches its budget ceiling after one re-lint.** A lint run's intake budget is 1. `authoring.md` allows two rounds of fixes, which is three dispatches; the ledger check demands a human ruling at twice the original budget, which is two. | 2026-12-03: three of four lint runs failed once, and each needed the owner's ruling to close. The owner gave one ruling for all four. | Decide which rule gives way: the ceiling for a run whose only phase is `protocol-lint`, or the round cap. |
| TD-34 | **The test lanes cost more than any other lane, and most of it is context.** In `los-tres` run `2026-12-03-436-result-row-tags` each test order made about 110 requests, its context grew to between 269k and 309k tokens, and tool waiting was about 8 of 21 minutes. The run's lanes read 95.8M cached tokens, the highest recorded. | Lane transcripts for that run and for `2026-12-03-s3-9-delete-feed`, read on 2026-12-03. | Try splitting the test order so each holds a smaller context, on one run, and compare with `run_stats.py`. Belongs with the owner's review of the test strategy. |
| TD-35 | **A lane that ran and has no ledger row passes the close check.** `check_report.py --require-heads` checks that every Artifacts row has a head file, not that every head file has a row. `spent:` is counted from the rows, so the budget under-counts too. Only prose covers it: the row is written before the artifact is read, and from v0.10.17 a resumed session compares the head files with `## Artifacts`. | Tested on a scratch copy of `los-tres` run `2026-12-03-dec3-cleanups` with its last row removed: the sweep and `ledger.py` both report ok. No real run recorded. | Fail the ledger check on a head file with no row, about ten lines and a test. Reopen on the first real one, or before sending the ledger call and the next dispatch in one response. |
| TD-36 | **Two agent files describe a head step that no longer happens.** `docs-engineer.md` and `scout.md` say the orchestrator derives their head with `--emit-head` before it routes. Since the handback hook, the hook checks the head and hands the lane the derived one. Neither lane acts differently because of it. | Lint `2026-12-03-hook-checked-head`, slots 01 to 03, risks. | Reword both in the next edit that touches either file. |
| TD-30 | **The tree checks for another live run cover tracked projects only.** **By choice.** `orchestrator.md` § 8 checks `git status` before the branch and the current branch before each commit; a project with no tracker has neither moment. There the human commits, so edits left by earlier runs are normal and the same check would fire on every run. § 1's question at intake covers a live run in every project. | Lint `2026-12-03-parallel-runs`, slots 01 and 02, risks. | Reopen on the first two live runs that mix edits in a project with no tracker. |

---

## Enforcement map

What backs each rule today. A rule you believe is enforced, and isn't, is
worse than one you know is on trust.

| Rule | Backed by |
|---|---|
| No lane commits | hook — `pre_commit_gate.py`, wired in `portfolio` only. A project with a tracker lets the orchestrator commit to the run's branch (`orchestrator.md` § 8); its deny list blocks merge and force-push |
| Reports use the protocol shape | script + hook — `check_report.py`, `report_artifact_gate.py` on every write under `runs/` |
| A report head matches its artifact | hook — `report_head_gate.py` at `SubagentStop`, bounded at two holds |
| Bullets stay routable | script — on the four gate lanes only; advisory elsewhere by choice |
| Every gate ran or was skipped on purpose | script — close-out sweep reads the gate set from `phases.md` |
| Every phase is accounted for | script — close-out sweep |
| `spent` equals the dispatches made | script — close-out sweep |
| A human ruling is written down | script — `decisions.md` required past a declared human stop |
| The ledger header is coherent; `Open` holds only what is open | script — close-out sweep |
| Planning artifacts carry a brief | script — `check_report.py`; usefulness unchecked |
| Agent frontmatter parses; model and effort pinned | command + script — `claude plugin validate`, `check_agents` |
| The validator, hooks and checks are correct | tests — `test_check_report.py` 228, `test_hooks.py` 41, `test_ledger.py` 61, `test_check_network_edit.py` 17, `test_pine_check.py` 55, `test_run_stats.py` 24, `test_usage.py` 30 |
| A script change leaves the verdict on every real closed run unchanged | script — `replay_corpus.py` against `corpus/baseline.json`; local only, 24 runs |
| An unfinished run is seen again | prose — intake lists every ledger not `CLOSED` and the human resumes, drops or leaves it |
| A run survives a restart | the ledger on disk |
| Read-only lanes don't edit | tool grant — no `Edit`; see TD-10 |
| A network file edit is sound | gate by judgment — TD-03, TD-04 |
| A network file edit was gated at all | script — `check_network_edit.py --strict`, exit 1. `network_edit_gate.py` at `Stop` is the reminder that it exists, not the enforcement: a `Stop` hook releases after one hold, does not block on a timeout, and is one settings line from gone. The enforcement point is the commit, TD-05 |
| A technique skill is called when triggered | prose + field — TD-01, TD-02 |
| The orchestrator is the entry point | prose in four `CLAUDE.md` files, two live samples in `los-tres` — TD-11 |
| A work order's claims are true | prose — TD-06 |
| A pack section is read when needed | prose + `## Index` — TD-08 |
| `scope` fences a work order | prose, by choice — TD-09 |
| A lane removes only what its `scope` covers or the run created | prose, by choice — TD-31 |
| A run leaves nothing behind | prose — the close checklist in `orchestrate-feature`; TD-32 |
| The host's check is read where the profile names one | prose, by choice — the head and close checklists in `orchestrate-feature`; TD-37 |
| A run's intake estimate and network version are on record | script — `ledger.py` stamps `intake:` and `network:` on the first write and refuses to set either |
| A lane dispatch's tokens and duration are on record | hook — `report_head_gate.py` at `SubagentStop` calls `usage.py`; it never holds a lane, so a missing file means unmeasured. Installed per repo, TD-14 |
| The orchestrator's tokens for a run are on record | script, run by hand — `usage.py` over the project's transcript folder; TD-20 |
| A run's cost matches its plan | nothing — the 2x ceiling is the only stop; TD-21 |
| The orchestrator decides well | nothing — TD-18 |
| The grill sends the right decisions to the human | nothing — TD-18, TD-22 |
| A report's contents are true | nothing can — that is what the gates are for |
