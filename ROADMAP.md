# Roadmap — `.agentic`

How the network gets better from here. Problems live in
[`TECH-DEBT.md`](./TECH-DEBT.md); this file orders the work that fixes them.

**Rules for this file.**

- Every item cites the debt IDs it closes, or says it is new capability.
- When an item ships, delete it here, delete its debt rows, and say what shipped
  in the commit message that ships it.
- Change priorities on evidence from runs, not on a hunch.
- **A run that is mid-flight is not an item here.** Its ledger carries `status`,
  `next` and `blocked_on`, and that is the authority; a copy in this file is a
  second place to go stale. This file is for changes to the network itself.

Last reviewed: 2026-12-22, at v0.10.32.

---

## The order, and why

v0.10.0 does its job, and is tagged as the baseline. So the order is: measure
before changing, build the cases that can score a change before making it, and
leave the changes that touch behaviour for last.

The review of 2026-12-22 read the 110 `los-tres` runs since v0.10.10. Lanes
that did not finish fell from 5.7% to 3.0%, and the ledger's model column
matched what ran in every measured dispatch. Over the same runs dispatches a
run rose from 8.4 to 12.7, re-plans from 1.2 to 2.8, and rulings asked of
the owner from 6.2 to 12.2. So the lanes, the ledger and the gates stay, and
the next work makes the network smaller: 4c, then 4e and 4a. No new rule
goes in while a trial below has no ruling.

## How every change below ships

A change to an agent, a skill, the protocol or a script follows these steps.
They exist so that a change which makes the network worse is seen at once and
undone in one command.

1. No network edit while any run is open: scripts, agent files and protocol
   are loaded live, so an open run would finish on a mix of old and new rules.
2. One change, one version bump in `plugin.json`, one tag.
3. The script tests pass, and `replay_corpus.py` reports every real run
   replaying as the baseline.
4. A `protocol-lint` run passes for an edit to an agent, a skill or the
   protocol.
5. The eval cases that cover the changed file run before and after: one case,
   one run by default; anything larger is costed and agreed first. A case
   whose lane writes a file needs `--allow-tools Write Edit` on the command;
   without it nothing is saved and every grader fails (TD-40).
6. One real run is watched, and its numbers compared with the stats of the
   runs before it.
7. Worse means back to the previous tag.

## 1 — Measure

No behaviour changes. Everything here reads ledgers or adds a field.
`run_stats.py` prints what is measured so far; run it before and after every
change below.

| # | Item | Closes | Done when |
|---|---|---|---|
| 1d | Built 2026-12-03 (v0.10.16): `usage.py` splits the main session's transcript by run and writes `usage-orchestrator.json`; `run_stats.py` prints its requests, cache-read tokens, context peak and share of the run. Remaining: nothing runs it at close, so run `usage.py` over the project's transcript folder before reading a cost table | TD-20 | a run's cost includes the session that dispatched it |

## 2 — Evals

| # | Item | Closes | Done when |
|---|---|---|---|
| 2a | A fourth intake case, from a project that is not a web app | TD-18 | the intake set is not all `los-tres` |
| 2b | A fourth grill case: a planning artifact with nothing open. And a fixture that carries the facts the real stop already had, so the go is asked in round one | TD-18 | the grill set covers the empty case, and a case scores what was asked, not what was held |
| 2c | Gate cases from the recorded FAILs: the work a gate failed, and the same work fixed | TD-18 | a gate change can be scored on a case it should fail and one it should pass |

## 3 — Enforce

Each item is one version.

| # | Item | Closes | Done when |
|---|---|---|---|
| 3a | Built 2026-11-20 (v0.10.6): `plugins/agentic-core/hooks/hooks.json` ships the write check, the handback gate and the stop record through `hooks/run.py`, silent where no `.agentic.json` is found or the repo wires the same script itself. Changeover done 2026-11-21: no bound repo's `settings.json` names either script any more (`los-tres` has run three times on the plugin's hooks). Remaining: watch the first run in each of the other five repos | TD-27 | a bound repo with no hook entries of its own still gets head files, usage files and a held bad handback |
| 3b | `los-tres` and `los-tres-collector` have `.github/workflows/gate.yml` (delivered by runs, seen 2026-11-21). Done 2026-12-02: `gate` is a required check on `los-tres` `main`, and a branch must be up to date with `main` to merge. Remaining: the `tradingview` workflow as a work order there. `los-tres-collector` is private on a free plan, where the host offers no required checks | TD-26 | a red gate blocks the pull request |
| 3c | Built 2026-11-21 (v0.10.7): `orchestrator.md` § 3 runs the profile's `## Readiness` command before the first build order, and `los-tres` declares `npm run db:up`. Watched 2026-11-21: run `2026-11-21-s2-4-hide` ran it at the build go and it passed. Remaining: add the block to `los-tres-collector` and the other projects that need a stack | TD-23 | Docker being down costs a sentence, not a dispatch |
| 3d | Done 2026-11-20: `scripts/hooks/pre-commit` is installed in this repo's `.git/hooks` | TD-05 | an unlinted network edit cannot be committed |
| 3e | Done 2026-11-21: the paragraph is in `los-tres` and `los-tres-collector`. Two live tests in `los-tres` (one before the edit, one after, a headless session stopped after two turns) both loaded `orchestrate-feature` first | TD-11 | a matching request opens a run, not `diagnosing-bugs` |
| 3f | Built 2026-12-03 (v0.10.11): one live building run per checkout (`orchestrator.md` § 1), the branch cut from the remote default branch and the default branch merged before `close` (§ 8). Watched 2026-12-03: `los-tres` runs `436-result-row-tags` and `s3-9-delete-feed` built side by side in two checkouts. Each branch came from `origin/main`, no commit landed on the other's branch, seven files were changed by both and merged clean. Both closed before either merged, so the merge before `close` never fired (the Watching row covers it) | new capability | two runs close side by side with no commit on the other's branch, and no worse than the runs before them |
| 3h | Rule on work orders sent as files. From 2026-12-14 the `los-tres` orchestrator writes each order to `<nn>-order.md` and sends the lane its path; `orchestrator.md` § 6 does not describe it. Adopt it there, or forbid it. First read whether it adds an orchestrator request per dispatch: the records are complete from the backfill of 2026-12-22 | TD-42 | § 6 says how an order reaches a lane, and the runs do that |

## 4 — Optimise

Only with the numbers from 1 and the cases from 2. Each item is one version and
is undone if the watched run is worse.

| # | Item | Closes | Done when |
|---|---|---|---|
| 4a | Move the decision classes the owner accepted as recommended every time to the grill's assumed list, one class at a time. Asked rulings rose from 6.2 a run at v0.10.10 to 12.2 at v0.10.30. First step, read-only: read the rulings of the 24 runs at v0.10.30 and list the kinds accepted as recommended every time, for the owner to pick from | TD-22 | fewer active rulings a run, and no ruling reversed after the fact |
| 4b | Derive the build budget after `design` returns, not at intake. v0.10.15 took the smaller half: a dispatch the request itself orders is counted at intake | TD-21 | re-plans caused by the build split stop |
| 4c | Condense `protocol/orchestrator.md` from 1,018 lines to about 400, every rule kept, in three cuts of one version each: § 1 the ledger (349 lines), then § 3 and § 4 (313), then § 2 and § 5 to § 8. Each cut first lists the section's rules, and the lint checks the cut against that list; reasons and history move to `ARCHITECTURE.md`. While listing, mark the rules only `los-tres` needs, for a later move to its profile | TD-19 | intake reads under 1,200 lines, lint passes, the intake and grill cases score as before |
| 4d | `scripts/check_pack.py` — index rows ↔ headings | TD-08, TD-03 | an index row naming a missing heading fails a check instead of an Opus read |
| 4e | Fewer orchestrator requests per dispatch. Built 2026-12-03: one ledger call at a head when the hand-back is enough (v0.10.17), and no second check of a head the hook saved (v0.10.18). Before, on five `los-tres` runs: 6.5 requests per dispatch, 2.4 of them a ledger call alone. Measured 2026-12-03 on the two runs after: requests spent re-checking a head fell from 18 and 7 a run to 0 and 3, and a second ledger call followed 8 of 20 dispatches, down from 16 of 18. Requests per dispatch did not fall: 7.7 and 6.6, against 6.7 and 6.4. One run made 17 ledger calls that changed only `next:`, against 8 in the run before it. Measured 2026-12-22 on 110 runs: 7.2 requests per dispatch at v0.10.10, 7.3 at v0.10.11 to .19, 7.2 at v0.10.20 to .29 and 6.9 at v0.10.30, so neither version moved the figure; the orchestrator's share of a run's cache-read tokens fell from 30% to 24%. Remaining: consider sending the ledger call and the next dispatch in one response, which needs TD-35 closed first | TD-20 | 5 requests per dispatch or fewer, and no run with a head file that has no row |
| 4g | The engineer at `low` effort, a trial by the owner's ruling of 2026-12-08 (v0.10.30). Read 2026-12-22 on `los-tres`, build dispatches at `medium` (v0.10.20 to .29, 57 of them) against `low` (71): requests per dispatch 47 to 18 on backend and 35 to 21 on frontend, output tokens 45.5k to 25.8k and 32.5k to 18.3k, cache-read tokens 9.1M to 2.9M and 6.3M to 3.0M; minutes 11.2 to 10.2 and 7.8 to 10.8; dispatches not `DONE` 18.5% to 9.1% and 23.3% to 8.2%. Change requests on build lanes rose from 0.26 to 0.48 per build dispatch, all but one raised by a gate; most runs at `low` were the look-and-feel epic, where the UX review finds more. Kept by the owner's ruling of 2026-12-22. Back to `medium` if the rate stays above 0.4 over the next ten story runs outside that epic, or if a build defect reaches `main` | new capability | ten story runs outside the look-and-feel epic at 0.4 change requests per build dispatch or fewer |

## Later

| # | Item | Closes | Done when |
|---|---|---|---|
| 5 | Decide `frontend-design` in `portfolio`: write its trigger into `frontend.md`, or disable it | TD-12 | no enabled skill without a pack trigger |
| 6 | First `datoro` run on a small real request | TD-15 | a closed datoro run in the corpus |
| 7 | Cross-check the tech lead's own `skill_calls:` | TD-02 | some reader other than the author judges it |
| 8 | Delete `build-story` from portfolio through a portfolio run | TD-13 | the skill is gone from the repo |
| 9 | Review skill-call honesty across 5 runs with a technique trigger | TD-01 | a decision: keep the field as is, or strengthen it |
| 10 | Use or drop the unused tool-server tools | TD-16 | each tool appears in a run, or is removed |
| 11 | Clear the four over-length bullets left in `authoring.md` (`:357-360`, `:220`, `:223`, `:230` when filed) | TD-03 | the file that sets the bullet limit no longer breaks it |

## Watching — reopen only on evidence

| Trigger | Then | Debt |
|---|---|---|
| First recorded scope-fence breach | enforce the fence mechanically, and bound `Bash` writes with it | TD-09, TD-10 |
| A gate finding traced to an unsourced work-order claim | add a sourcing check to the ledger script | TD-06 |
| A run that should have re-opened a skipped phase and did not | make the re-read a ledger step | TD-07 |
| A second Artifacts row naming the orchestrator as the agent | an eval case, and a check in `ledger.py` | TD-24 |
| The integration gate passes work a later gate or the owner rejects | calibrate it against that case | TD-18 |
| The owner wants `claude --worktree` or agent view for runs | bind from the main checkout and keep runs there | TD-29 |
| Two live runs mix edits in a project with no tracker | move the tree checks from `orchestrator.md` § 8 to where every project reads them | TD-30 |
| A lane removes a path outside its order's `scope`, or something the run did not create | check removals against the order's `scope` in a hook | TD-31 |
| A run closes with a `leftover` row carried, or the owner finds something a run left behind | make an open `leftover` row fail the close-out sweep | TD-32 |
| A bug reaches `main` that a test dropped under v0.10.21 would have caught | re-read the test-target kinds in `PROTOCOL.md` § 2 against that case; a second one backs out v0.10.21 and v0.10.22 together | TD-39 |
| A red check goes unseen and costs a run, or a project whose host does not enforce its check names one | make the close-out sweep require a `check` entry on `gates:` | TD-37 |
| A pull request that fell behind after its run closed conflicts, or its gate goes red, on update | a rule for the merge after close, in `orchestrator.md` § 8 | — |
