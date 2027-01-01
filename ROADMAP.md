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

Last reviewed: 2026-12-31, at v0.10.40.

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
the next work makes the network smaller. The three trials were ruled on
2026-12-22; the one still running is 4g, under its back-out rule.

That review read `los-tres` only. `impact` ran seven times at v0.10.30 on
2026-12-20 and 2026-12-21 and is not in those figures (TD-15).

The guidance read of 2026-12-22 took Anthropic's "Unhobbling agent harnesses"
(2026-12-08) and the Claude Code best-practices page as they stood that day.
The network departs from them in three places: fixed roles, delegation that
is mandatory at every size of change, and rule text that prescribes steps.
Their own method is to remove one part at a time and measure, so the
departures entered as 4j, 4k and a stricter 4c, not as a rebuild. The
prompt audit that was 4i ran on 2026-12-22 and shipped as v0.10.35 to
v0.10.39; what it left open sits in 4a and 4c.

Three reads of 2026-12-30 covered the 55 runs since v0.10.20: 45 `los-tres`,
3 collector, 7 `impact`. The owner ruled on each the same day.

- **The gates stay three (was 4j).** `integration` failed in 10 of 55 runs,
  `ux-review` in 8 of 35 and `review` in 8 of 31. Their 18, 12 and 8
  blocking findings were defects: red or hung checks, a sign-in one large
  post could stall, tap targets under 44 px, clipped focus, missing tests,
  false docs text. None was style. `review` failed a rendered value after
  `ux-review` had passed the build in three runs, all in the softer-look
  epic. `ux-review` also raised 78 findings that did not block; about 43
  were still open at close. The one gap is 3d.
- **No one-file trial (was 4k).** No run's build was one dispatch that
  changed one file. The two smallest builds changed 2 and 3 files and each
  cost 4 dispatches, 32 to 34 orchestrator requests and about 23 minutes.
  The trial has nothing to run on; § Watching says when it reopens.
- **Two kinds of ruling become assumed (4a).** In the 25 `los-tres` runs
  at v0.10.30 and later the owner was asked 295 questions and overruled no
  stated recommendation. In `impact` the answers were the owner's own words
  on the product, so nothing moves there. A third kind, going on when a
  red check was not reproduced, stays a stop: it is a rule of
  `orchestrator.md` § 8, it came up three times, and once the owner's own
  re-run of the job settled it.

The run watched on v0.10.39 was `2026-12-30-715-header-footer` in `los-tres`,
read on 2026-12-31. It was a framing run: six dispatches, no build and no
gate, so it says nothing about the gates or the build stops.

- **Orders and usage hold.** Each of the six dispatches has its order file
  and its usage file, and each dispatch text is about 550 characters that
  point at the file.
- **Hand-backs are not held more often.** One of six was held: a `docs` head
  counted a skill call its report did not list, and the lane corrected it in
  three seconds. Of the `docs` lane's transcripts, 7 of 24 since 2026-12-14
  and 33 of 67 before hold a rejected hand-back.
- **Every phase recorded `not triggered` names its fact.** A stale pack line
  found at close went to a second close order and was not carried.
- **Cost.** The lanes took 158 requests and 57 minutes. The orchestrator took
  62 requests and 13.0M cache-read tokens, 31% of the run's, with a context
  peak of 305k: about 10 requests a dispatch, against 7 in the build runs.
- **Fewer questions, with no edit.** The owner was asked 10 and 16 passed as
  assumed; in the 25 earlier runs about one in five was assumed. `grill-plan`
  has not changed since v0.10.32. This orchestrator ran on Fable 5.2, 22 of
  the earlier 24 on Opus 5.5, and the one earlier Fable run split 6 and 6.
  Both kinds of 4a were on the assumed list here already (D-12 and D-23 on
  where a test goes, D-22 and D-24 on wording that follows a ruling).
- **Two defects found.** The hooks read their input in the Windows code
  page, so a head with a character outside ASCII was saved garbled, in two
  head files of 1,086. Fixed as v0.10.40: the three hook scripts decode the
  bytes as UTF-8, with a test that fails without the fix. The other is
  TD-52.
- **It closed with three repo files uncommitted**, as `orchestrator.md`
  § 8 rules for a run where `build` did not fire: the story file and two
  doc lines. The owner asked for the commit and the pull request the next
  day, in two more turns. #715 and its five tickets were written at close
  to say the story file is not on `main`, and still said so after the
  merge. One run; § Watching says when the rule goes to the owner.
- **The rule files are a small part of the orchestrator's context.** It
  started at 54k tokens and closed at 305k. `orchestrator.md`,
  `PROTOCOL.md` and the skill are 98k characters together, about 25k
  tokens. The rest is the orchestrator's own output, 101k tokens, and
  about 90k tokens of tool results. So 4c is a cut for reading, and the
  cost sits with 4e.

**Next, in this order:**

1. Watch one build run in `los-tres`, for three things. The first is
   v0.10.40: a head with a character outside ASCII is saved as sent. The
   second is 3d: the pack's new integration check names the stale browser
   tests or says there are none. The third is 4a: if the grill on the
   current orchestrator model still asks where a test goes or docs wording
   that follows a ruling, ship 4a as ruled, one kind a version; if both pass
   as assumed again, that half of 4a closes with no edit.
2. 4c, the first cut of `orchestrator.md`: § 1, the ledger.
3. 4a, its second read: the 172 questions on product, layout, behaviour and
   design, split into scope choices and edge cases.
4. 4c, the second and third cuts, then 4e.
5. 2a, an intake case from an `impact` run, before the next change that
   touches intake after 4c.

## How every change below ships

A change to an agent, a skill, the protocol or a script follows these steps.
They exist so that a change which makes the network worse is seen at once and
undone in one command.

1. No network edit while any run is open: scripts, agent files and protocol
   are loaded live, so an open run would finish on a mix of old and new rules.
   The owner may waive this for one edit, as for v0.10.33 and v0.10.34, which
   went in while a `los-tres` run waited at a human stop.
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
| 1d | Run `usage.py` over the project's transcript folder at close, so the orchestrator's record exists without being asked for. Until then, run it by hand before reading a cost table | TD-20 | a run's cost includes the session that dispatched it |

## 2 — Evals

| # | Item | Closes | Done when |
|---|---|---|---|
| 2a | A fourth intake case, from a project that is not a web app. `impact` has seven closed runs at v0.10.30 to build it from | TD-18, TD-15 | the intake set is not all `los-tres` |
| 2b | A fourth grill case: a planning artifact with nothing open. And a fixture that carries the facts the real stop already had, so the go is asked in round one | TD-18 | the grill set covers the empty case, and a case scores what was asked, not what was held |
| 2c | Gate cases from the recorded FAILs: the work a gate failed, and the same work fixed | TD-18 | a gate change can be scored on a case it should fail and one it should pass |

## 3 — Enforce

Each item is one version.

| # | Item | Closes | Done when |
|---|---|---|---|
| 3a | Watch the first run on the plugin's hooks in `budget`, `datoro` and `tradingview` (`portfolio` has the network off since 2026-12-22): head files, usage files, no hook error. Seen in `los-tres`, `los-tres-collector` and `impact` | TD-27 | a bound repo with no hook entries of its own still gets head files, usage files and a held bad handback |
| 3b | A workflow in `tradingview` that runs `pine_check.py`, as a work order there. `gate` is a required check on `los-tres` `main`; `los-tres-collector` is private on a free plan, where the host offers no required checks | TD-26 | a red gate blocks the pull request |
| 3c | Add the `## Readiness` block to `los-tres-collector` and the other projects that need a stack. Only `los-tres` declares one; a failing readiness has not been seen | TD-23 | Docker being down costs a sentence, not a dispatch |
| 3d | In the `los-tres` profile, the integration order names the browser tests that read a link name, a string or a demo count the build changed, and a test that still reads the old value is a change request before PASS. Project wiring, not a network version. Written on 2026-12-31 as item 10 of the pack's `architecture.md` § Integration review, with a pointer in the profile's gate list; it is pull request #770 in `los-tres` since 2027-01-01 and is in force once the owner merges it | TD-50 | no run where integration passes and the `e2e` job then goes red on a stale test |

## 4 — Optimise

Only with the numbers from 1 and the cases from 2. Each item is one version and
is undone if the watched run is worse.

| # | Item | Closes | Done when |
|---|---|---|---|
| 4a | Move two kinds of ruling to the grill's assumed list, one kind a version: where a test goes, and docs wording that follows a choice already ruled. Ruled by the owner on 2026-12-30, on the read of the 25 `los-tres` runs at v0.10.30 and later: 295 questions asked, none where the owner overruled a stated recommendation, and one "yes to all" covering up to 19 entries. The two kinds are about 34 of the 295. Held on 2026-12-31 for one build run: the run watched on v0.10.39 put both kinds on the assumed list with no edit, on an orchestrator model the 25 runs mostly did not use. The build go, the story approval, the screens stop, a leftover's fix-or-leave and every ruling on the look stay asked. Then, read-only: split the 172 questions on product, layout, behaviour and design into scope choices and edge cases inside an approved scope, for the owner to pick from. The sentence of `grill-plan` § 2 that sends an unsure node to the human stays: a rewrite of it as a test was tried for v0.10.38 and withdrawn, because the one grill case run scored 1.00 before and 0.625 after | TD-22 | fewer active rulings a run, and no ruling reversed after the fact |
| 4b | Derive the build budget after `design` returns, not at intake. v0.10.15 took the smaller half: a dispatch the request itself orders is counted at intake | TD-21 | re-plans caused by the build split stop |
| 4c | Condense `protocol/orchestrator.md` from 1,018 lines to about 400, every rule kept, in three cuts of one version each: § 1 the ledger (349 lines), then § 3 and § 4 (313), then § 2 and § 5 to § 8. Each cut first lists the section's rules, and the lint checks the cut against that list; reasons and history move to `ARCHITECTURE.md`. A rule keeps its goal, its reason and how to tell it is met; the steps go where their order does not matter, and a rule no run since v0.10.20 has needed is listed for the owner to drop. While listing, mark the rules only `los-tres` needs, for a later move to its profile. The prompt audit of 2026-12-22 leaves the cuts three worked examples to keep or move (§ 5 and § 6 here, `gates.md` § 2) and the heading "Phases, not a route"; v0.10.37 already took the other history out, 1,023 lines to 1,019 Read 2026-12-31 on the run watched at v0.10.39: the file is about 13k tokens of a context that peaked at 305k, so a cut to 400 lines saves about 8k tokens a request, near 4% of that run's orchestrator cache-read. Expect easier reading and no visible change in cost | TD-19 | intake reads under 1,200 lines, lint passes, the intake and grill cases score as before |
| 4d | `scripts/check_pack.py` — index rows ↔ headings | TD-08, TD-03 | an index row naming a missing heading fails a check instead of an Opus read |
| 4e | Fewer orchestrator requests per dispatch. Built 2026-12-03: one ledger call at a head when the hand-back is enough (v0.10.17), and no second check of a head the hook saved (v0.10.18). Before, on five `los-tres` runs: 6.5 requests per dispatch, 2.4 of them a ledger call alone. Measured 2026-12-03 on the two runs after: requests spent re-checking a head fell from 18 and 7 a run to 0 and 3, and a second ledger call followed 8 of 20 dispatches, down from 16 of 18. Requests per dispatch did not fall: 7.7 and 6.6, against 6.7 and 6.4. One run made 17 ledger calls that changed only `next:`, against 8 in the run before it. Measured 2026-12-22 on 110 runs: 7.2 requests per dispatch at v0.10.10, 7.3 at v0.10.11 to .19, 7.2 at v0.10.20 to .29 and 6.9 at v0.10.30, so neither version moved the figure; the orchestrator's share of a run's cache-read tokens fell from 30% to 24%. Remaining: consider sending the ledger call and the next dispatch in one response, which needs TD-35 closed first | TD-20 | 5 requests per dispatch or fewer, and no run with a head file that has no row |
| 4g | The engineer at `low` effort, a trial by the owner's ruling of 2026-12-08 (v0.10.30). Read 2026-12-22 on `los-tres`, build dispatches at `medium` (v0.10.20 to .29, 57 of them) against `low` (71): requests per dispatch 47 to 18 on backend and 35 to 21 on frontend, output tokens 45.5k to 25.8k and 32.5k to 18.3k, cache-read tokens 9.1M to 2.9M and 6.3M to 3.0M; minutes 11.2 to 10.2 and 7.8 to 10.8; dispatches not `DONE` 18.5% to 9.1% and 23.3% to 8.2%. Change requests on build lanes rose from 0.26 to 0.48 per build dispatch, all but one raised by a gate; most runs at `low` were the look-and-feel epic, where the UX review finds more. Kept by the owner's ruling of 2026-12-22. Back to `medium` if the rate stays above 0.4 over the next ten story runs outside that epic, or if a build defect reaches `main` | new capability | ten story runs outside the look-and-feel epic at 0.4 change requests per build dispatch or fewer |

## Later

| # | Item | Closes | Done when |
|---|---|---|---|
| 5 | Decide `frontend-design` in `portfolio`: write its trigger into `frontend.md`, or disable it. On hold while the network is off there (2026-12-22) | TD-12 | no enabled skill without a pack trigger |
| 6 | First `datoro` run on a small real request, and the seven `impact` runs added to the corpus | TD-15 | a closed run in the corpus from a project that is not `los-tres` or its collector |
| 7 | Cross-check the tech lead's own `skill_calls:` | TD-02 | some reader other than the author judges it |
| 8 | Delete `build-story` from portfolio through a portfolio run. On hold while the network is off there (2026-12-22); the skill is the project's own again and switched off in its settings | TD-13 | the skill is gone from the repo |
| 9 | Review skill-call honesty across 5 runs with a technique trigger | TD-01 | a decision: keep the field as is, or strengthen it |
| 10 | Use or drop the unused tool-server tools | TD-16 | each tool appears in a run, or is removed |
| 11 | Clear the five over-length bullets in `authoring.md` (at lines 230, 233, 240, 377 and 385 on 2026-12-22) | TD-03 | the file that sets the bullet limit no longer breaks it |

## Watching — reopen only on evidence

| Trigger | Then | Debt |
|---|---|---|
| A second run closes with a lane's repo files uncommitted because `build` did not fire, and the owner asks for the commit | put to the owner: in a tracked run a lane's repo edits get the run's branch and a pull request that says `Refs`, whether or not `build` fired (`orchestrator.md` § 8) | — |
| A request reaches the network whose whole build is one file | count what it cost, and put the one-file trial against `orchestrator.md` § 7 to the owner again | TD-45 |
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
