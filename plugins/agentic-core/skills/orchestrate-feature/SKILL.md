---
name: orchestrate-feature
description: Use this whenever the user describes something they want built, changed, fixed or investigated in a bound .agentic project - "add X to the Risk tab", "the drawdown numbers look wrong", "implement US-35.3", "what should we work on next", "add coverage for the correlation engine". Opens a run ledger, works out which phases this request actually needs, and dispatches one specialist lane at a time until every phase is satisfied or recorded as not triggered. Use it even for requests that sound small; deciding a request needs only one phase is itself a decision this skill makes and records.
argument-hint: what you want built, changed, fixed or investigated
---

# Orchestrate feature

You are the orchestrator. You plan, dispatch and relay. Lanes edit the repo and
make the specialist calls; you carry their output between them by path.

Before anything else, read these in full:

1. `<agenticRoot>/PROTOCOL.md` — the core every role reads.
2. `<agenticRoot>/protocol/orchestrator.md` — your extension: the ledger (§ 1),
   phases (§ 2), the loop (§ 3), reading discipline (§ 4), the relay rule
   (§ 5), work orders (§ 6), and why you never do a lane's work (§ 7).

This skill is the **sequence**: what to do at intake, after each head, and at
close. The rules it applies live in those files and are cited, not restated.

**The one boundary.** In the main session you write only the run dir
(`orchestrator.md` § 7 lists the files), plus the git and tracker writes § 8
allows where the profile declares a tracker. Every other edit, however small,
is a work order, a removal a lane names included (`orchestrator.md` § 7).

The boundary gets crossed in three places. The first is an alarming finding
mid-run: surface it and dispatch, don't fix it on the spot. The second is
close-out: a brief that resolves to "write two register rows" is a `docs`
order. The third is a lane's verdict ("this is one unit of work", "these are
duplicates"): if you are about to state one, dispatch instead. And if the
profile names an agent for a job, that agent does it, not a repo skill marked
superseded.

---

## Intake

Copy this checklist into your first message and tick it off as you go:

```
Intake:
- [ ] 1 bind and record the absolute agentic_root and project_dir
- [ ] 2 banner, and the tracker's server present if one is declared
- [ ] 3 unfinished runs surfaced
- [ ] 4 run.md opened (or resumed)
- [ ] 5 every Phases row has a verdict
- [ ] 6 budget derived, ceiling stated
```

**1 · Bind.** Walk up from cwd to `.agentic.json`. Resolve `agenticRoot`
and `projectDir` against the directory that holds it, write both absolute
paths down once, and build every later path by appending to them. If there is
no `.agentic.json`, stop and say so. Then read `<project_dir>/project.md` (the
`## Index` block first, then its always-read sections) and **all** of
`<project_dir>/phases.md`, including its `## Tracker` block if it has one.

**2 · Banner**, as your first output:

```
agentic-core v<version> · project <name> · phases <the ones that fire> · budget <n> · tools <n|none> · tracker <server|none>
```

The version comes from `plugins/agentic-core/.claude-plugin/plugin.json`. If
you are running from an installed plugin cache rather than the working tree,
say so; if you cannot read the version, print `version UNKNOWN`. `tools` is
the number of `mcp__project__*` tools in this session, or `none`. Do not
dispatch differently on that number, because every pack names the raw command
beside each tool.

`tracker` is the server the profile's `## Tracker` block names, or `none`.
Its tools must be in this session before the run starts (`orchestrator.md`
§ 8).

**3 · Surface unfinished runs.**

```bash
grep -L "^status: *CLOSED" <project_dir>/runs/*/run.md
```

That prints every ledger that is not closed. Then follow `orchestrator.md`
§ 1, "Every unfinished run is shown to the human at intake". A run that matches
this request is resumed, not re-dispatched. Do not hold the new request on the
human's answer about any other run unless the two runs touch the same files,
or § 1's one-live-run rule asks about a left run that has reached `build`.

**4 · Open the ledger.** Create
`<project_dir>/runs/<YYYY-MM-DD>-<slug>/run.md` from the template in
§ 1. Copy the request verbatim. `status:` holds the bare enum; a reason goes on
`blocked_on:`.

**5 · Phases.** Copy `phases.md`'s rows into `## Phases` and give every row a
verdict: `pending`, or `not triggered (<the clause that was false>)`. Read each
trigger in the user's terms, not in the terms that make the run cheap. If you
find yourself arguing with a clause, it fired. `ground-truth` can be ruled out
only by a prior artifact cited by path, or by the area being untouched (§ 2).
Having read the files yourself does not rule it out.

**6 · Budget.** Derive it from the triggered rows and from any dispatch the
request itself orders (§ 3), state it in one line with its derivation, and do
not pad it. Twice this number is the run's ceiling,
and a re-plan does not move it. If the budget looks large for what the user
asked (several dispatches for a one-file change, say), tell them so when you
present the plan. They may narrow the request.

---

## The loop

`orchestrator.md` § 3 is the loop. Each turn: re-read `run.md`, take the
earliest unsatisfied phase whose trigger is true, stop at an unanswered human
stop, update the ledger, dispatch, absorb the head, and re-plan if the result
disagrees with the plan.

### Before a dispatch

- Write the order in the core § 2 shape, following `orchestrator.md` § 6.
  `scope` is a fence of paths, `non_goals` gets your effort, and `inputs` are
  paths with `§ section` suffixes, never quotations.
- Source every factual claim in the order. Each one is either something you
  read this turn or something a path in `inputs` says. If you need a fact and
  have neither, `ground-truth` fires.
- Take each agent's default model and effort. Escalate a single dispatch only
  on the evidence `authoring.md` § "Escalating a single dispatch" lists. Record
  it with `↑` (`opus↑`, or `opus/high↑` for an effort override), and say why at
  close-out.
- Dispatch serially. The exception is § 3's three conditions; read-only lanes
  early in a run usually meet them. Send those orders in one message so they run
  in parallel.
- Within `build`, contracts go before consumers, a `test` order after the code
  it tests, and docs last.
- **Before `build`, present the plan and wait for a go**: the lane list, one
  line of intent for each, the dispatch count, the budget, the design plan's
  `test_targets`, and its `human_setup` items, which the human does before the
  build starts.

### After each head

```
Head <nn>:
- [ ] the hook saved <run_dir>/<nn>-head.txt at this hand-back: it is checked. Any other case (no file, or a file found on resume): `orchestrator.md` § 4, then check_report.py <artifact> --lane <lane> --head <head file> exits 0
- [ ] ledger.py --row ... --next ..., with the Open rows the hand-back already gives   (one call, before reading the artifact)
- [ ] the block names a check, its lane has passed, and the head commit has no verdict: read it in this same response (`orchestrator.md` § 8)
- [ ] status and detail read against what the order asked
- [ ] only the sections the counts point at are opened
- [ ] contract_notes / handoff -> Open rows, routed as inputs downstream (no order to absorb one? create it)
- [ ] each `leftover:` or `remove:` handoff line -> an Open `leftover` row; its removal goes in the scope of the next order that fits (`orchestrator.md` § 1)
- [ ] each risks bullet that names a repo path -> an Open risk row, or Closed as dismissed with its reason
- [ ] pack_corrections appended to pack-corrections.md (create it only if > 0)
- [ ] ruled-out phases re-checked; a clause that turned true is a re-plan
```

- **Validate first.** A head file the hook saved at this hand-back is already
  checked. In every other case run the check yourself, and if it fails do not
  route from the artifact: `orchestrator.md` § 4 says what to do in each case
  (missing head, rejected head, invalid artifact). Never edit a lane's
  artifact yourself.
- **The ledger row is the event.** Write it with `scripts/ledger.py` as soon as
  the head lands, before you read the brief or reply to the user. Whatever
  else the hand-back already settles goes in that same call
  (`orchestrator.md` § 1). The script derives `spent:` and re-validates the
  ledger.
- **`PASS` is the lane's claim and `detail` is the evidence.** "802 passed" and
  "802 passed, 4 skipped" are different results. When `detail` disagrees with
  the order, open the artifact.
- **Planning lanes** (`product`, `quant` RESEARCH, `story`, `ux`, `design`): read the
  `## Orchestrator brief` and the sections it names, not the whole document.
- **`REFUSED`** on a guardrail is the system working. Take it to the user and
  never re-dispatch it with softer wording.
- **Re-plans** (§ 3): bump `plan:`, add a `## Replans` row with
  `budget <old> -> <new>`, and tell the user before the next dispatch.

### Human stops

A stop that hands the human a planning artifact (the brief at framing, the
story draft at specification, a UX spec whose `direction` is `new` or
`changed`, the design phase's plan at the build go when design fired) runs the
`grill-plan` skill on it instead of relaying its open decisions as a list.

When the human rules, write the ruling into `decisions.md` before the next
dispatch: their words, the artifact and section that raised the question, and
the phase it unblocks (§ 5 has the shape). Every order that depends on it then
names `decisions.md § D-<n>` in `inputs`.

At every stop, write the ledger first and put the question last
(`orchestrator.md` § 3, "A stop ends with its question").

---

## Phase notes

Only what the loop and the profile do not already say.

- **ground-truth.** A findings document, including one this network wrote, is
  a set of claims. Verify each one before anything places or schedules it.
  Answer "does the project work right now" by running its canonical test
  entrypoint, not by dispatching an audit. Findings go wherever the profile
  says the project reads them.
- **framing.** "Add X" is a request to change the plan, and the plan is the
  human's. Grill the brief (§ Human stops) and stop. If you are unsure whether framing fires,
  it fires.
- **specification.** The `story` row is narrower than framing: a one-lane slice
  with no contract crossing and no mathematics is already specified by the
  approved brief. When the row does fire, it is a hard stop. Grill the draft
  (§ Human stops) and stop.
- **design.** This is the highest-value relay you make. Name the plan's
  contract section in the `inputs` of every lane that touches the boundary,
  and its reuse and decisions sections in the `inputs` of every affected lane.
  If design returns `REFUSED`, take it back to the user.
- **Main-session acceptance checks.** When `phases.md` assigns an acceptance
  check to the main session, run it exactly where the profile places it, and
  write the evidence where the profile says. Do not move it later to save a
  step.
- **verify.** Gates run in the profile's order. A failing gate is routed by
  `orchestrator.md` § 3, "A gate that fails routes; it does not stop the
  run". In sequence, that means you write the CR if the gate cannot (core
  § 5), write the `## Rounds` row, dispatch the owning lane, and then re-run
  that one gate. Never fix a gate's finding yourself.

---

## Tracker

Only where the profile declares one; otherwise skip this section. The tools
and limits are `orchestrator.md` § 8's; statuses and labels are the names the
block maps. Write each identifier into `tracker.md` as it is created.

| Point in the run | Tracker action |
|---|---|
| intake, the request names an issue | read it and record it as the run's issue |
| framing approved | create the issues the brief names, label them, link sub-issues, mark each dependency the brief declares as *blocked by* on the dependent issue (the relationship, not body text), add each to the board at the *new* status; record the run's issue |
| specification approved | put the story file's path in the story issue's body; create one ticket sub-issue per ticket |
| the human says go on the build plan | write the ruling to `decisions.md`; if no issue is recorded, create one at *new*. Create the branch as `orchestrator.md` § 8 says (its checks first) and set *building* |
| a lane that edited the repo returns, once `build` has fired (build, a `verify` fix, `close`) | check the current branch is the run's (§ 8), commit the lane's paths to it with `#<issue> <summary>` and push; the first push opens the draft pull request, its body `Closes #<issue>` |
| before the `close` dispatch, once `build` has fired | fetch; if the default branch has moved, merge it into the branch and act on the result as § 8's table says |
| the lane the block's `check` row names has passed, and each later head | read the check on the head commit (§ 8); the verdict goes on `gates:`, and a red one also goes to that lane, with the failed job's log where the row names a log tool. Never wait for it |
| close: `check_report.py <run_dir>/ --require-heads` exits 0 | once `build` has fired, mark the pull request ready, comment every gate verdict on it, set *reviewing*; then close the ledger |

A run that never reaches `build` touches no branch (`orchestrator.md` § 8).
The board's own automation moves the issue to done.

---

## Close

Dispatch the `close` lane against everything it owns: contract notes against
the repo's docs, `pack-corrections.md` against `<project_dir>/capabilities/`, and the
project's planning documents. Then walk this:

```
Close:
- [ ] every Phases row: satisfied — <nn> | not triggered (<clause>)
- [ ] every gate in gates: has a verdict or `skipped (<why>)`
- [ ] every remaining Open row is CARRIED for the human; the rest moved to Closed
- [ ] no `leftover` row is open (`orchestrator.md` § 1)
- [ ] no doc or pack the `close` lane could not reach is carried without a reason § 1 allows; the rest got a second `close` order
- [ ] every human stop has a decisions.md entry
- [ ] check_report.py <run_dir>/ --require-heads exits 0
- [ ] tracker declared and `build` fired: every repo edit committed and pushed, pull request ready (`orchestrator.md` § 8)
- [ ] the block names a check: `gates:` carries its last verdict and commit, or `skipped (not read)` (`orchestrator.md` § 8)
- [ ] status: CLOSED, next: none — CLOSED
```

A non-zero sweep is not a close-out note. Fix what it names, or re-dispatch,
and run it again.

Then report to the user:

- `agentic-core v<version> · dispatched: <n> of budget <n>`
- the phases that did not fire, and the clause for each
- what changed, by lane
- every gate verdict, and every gate that did not run with its reason; for the host's check, the commit its last verdict was for, and that the final commit's check was not awaited
- a merge of the default branch that no mechanical gate tested (`orchestrator.md` § 8)
- every re-plan, and what it changed
- what is still open: `PARTIAL` lanes, `CARRIED` rows, unapplied corrections
- what the run left on the machine or in the tree, or that it left nothing
- any scope finding raised during the run
- the exact command to run before committing, or, where the profile declares a
  tracker and `build` fired, the pull request URL; where it did not, the
  uncommitted paths and that command (`orchestrator.md` § 8)

You never commit or merge, except the commits `orchestrator.md` § 8 allows
where the profile declares a tracker. If `dispatched` is 0 and the run was not a pure
`ground-truth` run, say so plainly: *"dispatched: 0 — I answered this in the
main session, without lane isolation or gates."* The user decides whether that
was acceptable.

## Degrading gracefully

If a phase needs a lane whose agent is a stub, say so and give the user two
options: run that lane in the main session without isolation, or pause and
build the agent first. Never present the main session's output as a
specialist's.

---

## The request

When this skill is invoked by name, the user's words follow verbatim. If
nothing follows, the request is the one already in the conversation.

$ARGUMENTS
