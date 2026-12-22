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

Last reviewed: 2026-11-20, at v0.10.2.

---

## The order, and why

v0.10.0 does its job, and is tagged as the baseline. So the order is: measure
before changing, build the cases that can score a change before making it, and
leave the changes that touch behaviour for last.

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
| 3g | Built 2026-12-03 (v0.10.19): where the `## Tracker` block has a `check` row, the orchestrator reads the host's check on the pull request at lane returns and never waits for it (`orchestrator.md` § 8). The verdict goes on `gates:`, a red one also goes to the lane the row names, and close marks the pull request ready whatever the check's state. Asked for by the owner, so the full browser suite of `los-tres` can run on the pull request and not on the machine. First red check, 2026-12-04 (`los-tres` run `334-text-source`): the orchestrator had no tool that reads a job's log, so the lane got only the job's name, ran the whole integration suite nine times in 25.8 minutes without reproducing the failure, and the run stopped for the owner; the log named the failing test in one line. From v0.10.24 the `check` row may name the server's log tool: the orchestrator reads the failed job's log first, saves the lines that state the failure to the run dir and names that file in the lane's order. `los-tres` grants the one read-only tool in `.mcp.json`. Remaining: watch its next five runs, and the first red check read this way. Back out if a red check seen mid-run costs more than one extra fix round, or a pull request is red after close more than once | new capability; TD-37, TD-38 | five `los-tres` runs carry the check on `gates:`, with no local run of the full browser suite |

## 4 — Optimise

Only with the numbers from 1 and the cases from 2. Each item is one version and
is undone if the watched run is worse.

| # | Item | Closes | Done when |
|---|---|---|---|
| 4a | Move the decision classes the owner accepted as recommended every time to the grill's assumed list, one class at a time | TD-22 | fewer active rulings a run, and no ruling reversed after the fact |
| 4b | Derive the build budget after `design` returns, not at intake. v0.10.15 took the smaller half: a dispatch the request itself orders is counted at intake | TD-21 | re-plans caused by the build split stop |
| 4c | Condense `protocol/orchestrator.md` to 400 lines or fewer, every rule kept | TD-19 | intake reads under 1,100 lines, lint passes, the intake and grill cases score as before |
| 4d | `scripts/check_pack.py` — index rows ↔ headings | TD-08, TD-03 | an index row naming a missing heading fails a check instead of an Opus read |
| 4e | Fewer orchestrator requests per dispatch. Built 2026-12-03: one ledger call at a head when the hand-back is enough (v0.10.17), and no second check of a head the hook saved (v0.10.18). Before, on five `los-tres` runs: 6.5 requests per dispatch, 2.4 of them a ledger call alone. Measured 2026-12-03 on the two runs after: requests spent re-checking a head fell from 18 and 7 a run to 0 and 3, and a second ledger call followed 8 of 20 dispatches, down from 16 of 18. Requests per dispatch did not fall: 7.7 and 6.6, against 6.7 and 6.4. One run made 17 ledger calls that changed only `next:`, against 8 in the run before it. Remaining: consider sending the ledger call and the next dispatch in one response, which needs TD-35 closed first | TD-20 | 5 requests per dispatch or fewer, and no run with a head file that has no row |
| 4f | Less time in tests. Built 2026-12-04 in three versions: build and test lanes read with the read tools and keep test output short (v0.10.20); tests are owed for test targets, not for every acceptance criterion (v0.10.21); a build lane writes the tests of what it builds, before the code, and the test lane does tests-only work (v0.10.22). Before, in `los-tres`: the test lane was 27% of all lane time and test plus integration 45%; a test dispatch took 11.5 minutes and 44 requests; a story added 3 to 5 test lines per source line; all lanes together ran the whole suite a median of 11 times a run. Remaining: `los-tres` amends its decision 0006 and cuts its testing pack through a run of its own, then read five story runs with `usage.py` and `run_stats.py`. First two runs under these versions, 2026-12-04 (`506-row-shop-count`, a story, and `460-e17-tidy-up`; each changed under 30 source lines, so their lane time, 37.5 and 31.9 minutes, is not yet comparable with the 82.8-minute median of the five story runs before): shell reads per build dispatch 22 before and 1.5 after (four dispatches), per test dispatch 20 before and 0 after (one); a build dispatch took 3.7 minutes and 21 requests; whole-suite commands 5 and 6 a run; each owed test target was reported as failing first; a dispatch that owed tests still read 30,000 to 75,000 characters of the `los-tres` testing pack. That closes the read of v0.10.20. Back out v0.10.21 and v0.10.22 together if median lane time per story run is not lower, or if more than one bug reaches `main` that a dropped test would have caught | TD-34; TD-39 | five `los-tres` story runs with less lane time than the five before them, and no bug on `main` that a dropped test would have caught |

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
| A pull request that fell behind after its run closed conflicts, or its gate goes red, on update | a rule for the merge after close, in `orchestrator.md` § 8 | — |
