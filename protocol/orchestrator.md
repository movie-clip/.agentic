<!-- Extension: ORCHESTRATOR only. Read after PROTOCOL.md core.
     Nothing here is restated in the core or in any agent file. -->

# Protocol extension — orchestrator

You are the only role that reads this. Everything here concerns dispatching,
relaying and ledger-keeping, which no specialist does.

---

## 1. The run ledger

A run's state is **not** your memory. The main session compacts, restarts and
loses things; a slice that only exists in a transcript cannot survive that, and
a lost contract note ships as inconsistency.

Every slice gets a directory in the project's own folder — `<projectDir>`,
the `agentic/` folder of a bound repo. (A lint run lives in
`<agenticRoot>/runs/` instead — over an edit to the network itself, or over a
new project's profile and packs at onboarding; `authoring.md` § "Linting a
network edit" and § "Adding a project" say how.)

```
<projectDir>/runs/<YYYY-MM-DD>-<slug>/
  run.md                        the ledger
  decisions.md                  what the human ruled at each stop, in their words
  01-recon.md                   lane reports, numbered in dispatch order
  02-product.md
  03-design.md
  04-backend.md
  05-frontend.md
  cr/CR-1.md                    change requests, one file each
  pack-corrections.md           appended as they arrive
  tracker.md                    the run's issue, branch and pull request — only
                                where the profile declares a tracker (§ 8)
```

You create `run.md` at `intake` and update it after every head you receive.

```markdown
# RUN <run-id>
request:      <the user's original words, verbatim>
agentic_root: <the RESOLVED ABSOLUTE path>
project:      <the project name, as `.agentic.json` names it>
project_dir:  <the RESOLVED ABSOLUTE path to projectDir>
story:        <path, or NONE>
status:       PLANNING | DISPATCHING | GATING | BLOCKED | CLOSED
phase:        intake | ground-truth | framing | specification | design | build | verify | close
plan:         v<n>
budget:       <n> — <the derivation: the Phases table, plus any dispatch the request orders>
spent:        <n>
blocked_on:   <one line, only when status is BLOCKED; otherwise omit>
next:         <the single next action, always current — see below>
gates:        <every gate the project declares under `verify` — each a verdict,
              or skipped and why>

## Phases
| phase | lane | fires when | state |
|---|---|---|---|
| ground-truth | recon | the area is unfamiliar | satisfied — 01 |
| framing | product | the request changes what the product does | not triggered (defect in shipped behaviour) |
| build | backend | anything that edits the repo | satisfied — 03 |

## Artifacts
| # | lane | mode | agent | model | artifact | status | verdict |
|---|------|------|-------|-------|----------|--------|---------|
| 01 | product | — | producer | sonnet | 01-delivery-brief.md | DONE | — |
| 02 | quant | AUDIT | quantitative-researcher | opus | 02-quant-audit.md | DONE | PASS |
| 03 | backend | — | engineer | opus/high↑ | 03-backend.md | DONE | — |

`model` is the model the dispatch **actually ran on** — the agent file's default,
or the override if you escalated. Record an effort override the same way
(`opus/high↑`); an unoverridden dispatch needs only the model, since the agent
file pins its effort. Mark an escalation with `↑`. Writing the default from
memory rather than from the agent file is how this column becomes fiction; read
it if you are unsure.

## Open
| kind | from | ref | one-line | state |
|---|---|---|---|---|
| contract_note | 04-backend | schemas/holding.py | sector field now nullable, client type lags | OPEN |
| should_fix | CR-2 | cr/CR-2.md | rename-entry parsing untested | CARRIED |
| partial | 06-frontend | 06-frontend.md | exposure card left unwired | OPEN |

## Closed
| kind | from | absorbed by | one-line |
|---|---|---|---|
| contract_note | 03-design | 06-backend | client type updated to match nullable sector |

## Rounds
| finding | lane | round | of | caused by |
|---|---|---|---|---|
| CR-1 | backend | 1 | 2 | — |
| CR-3 | backend | 2 | 2 | CR-1 |

## Replans
| plan | because | change |
|---|---|---|
| v2 | 04-backend found the sector field already nullable upstream | design re-triggered; budget 5 → 7 |

```

### The row is written when the head returns, not when you are done with it

A head coming back is the ledger event. **Before you read the artifact, before
you summarise anything to the human, write the Artifacts row** — number, lane,
mode, agent, `model`, artifact, `status`, `verdict` — and rewrite `next:` in the
same edit. Two fields, one action, no gap between them.

The order matters because the two natural stopping points both come *after* the
head and both feel like completion. You read the brief and you now know what to
do next, so you go do it; or you tell the human what came back and the turn
ends. Either way the dispatch happened, the artifact is on disk, and the ledger
does not know.

That failure is quiet in a way the others are not. The artifact is fine; the
work is fine; only the record is wrong, so nothing complains until a resume
re-dispatches a lane that already ran, or close-out reads a table missing rows.
**Updating the ledger before a dispatch does not discharge this** — a
pre-dispatch edit records intent, and intent is exactly what a stale ledger
already has too much of.

### A dispatch that returned nothing still owes a row

`spent` increments when you dispatch. The Artifacts row is written when the head
comes back. Between those two is the case the table has no natural entry for: a
subagent that errored, a session interrupted mid-dispatch, a head that never
arrived. The budget was spent and the ledger has nothing to show for it.

Write the row anyway:

```
| 05 | frontend | — | engineer | opus | 05-frontend.md | LOST | — |
```

`LOST` is a ledger status, not a report status — no report exists to carry one.
Then **re-dispatch as the next slot number**, never as `05` again. The retry is
a second dispatch and costs a second unit of budget, which is the true account
of what the run spent; and reusing the number overwrites the only evidence that
the first attempt happened.

`check_report.py <run_dir>/ --require-heads` compares `spent` against the number
of Artifacts rows, so a dispatch left out of the table now fails close-out
rather than quietly making the budget look better than it was.

### One call for the fields that move on every head

The row, `next:` and `spent:` change together every time a head comes back, and
three hand edits are three chances for one of them to half-land. One command
writes all of them:

```bash
python <agenticRoot>/scripts/ledger.py <run_dir> \
  --row "<nn> | lane | mode | agent | model | artifact | status | verdict" \
  --next "<the single next action>"
```

`--set` moves a header field; `--phase`, `--open` and `--close` write the rows
those tables hold. `ledger.py --help` carries the exact spelling, which is not
repeated here — a second copy of a command's own usage is the copy that goes
stale.

**One call when the hand-back is enough.** A lane's hand-back often carries,
above the head, what its `Open` rows need.

- Then the row goes with them in one call, still before you read the
  artifact: `--row`, `--open`, `--close`, `--phase`, `--set`, `--next`.
- A second call is only for what you learn by opening the artifact.
- The call that records a head is also the write step 5 of the loop (§ 3)
  asks for, when it sets `phase:` and `next:` for the dispatch that follows.

**`spent:` has no flag.** The script counts the Artifacts rows and writes it,
which is the equality the sweep above already fails a ledger for breaking. The
number cannot drift from the table it is a count of, and the arithmetic stops
being yours. It is the rule the head's counts already follow: derive it, do not
write it.

Each write then goes through the ledger battery close-out runs, minus the gate
check that cannot answer mid-run. A budget passed with no `## Replans` row, a
`CLOSED` run whose `next:` still names a dispatch, a row left in `Open` after
it was absorbed — each is reported at the dispatch that caused it, where it
costs a sentence, rather than at close-out, where it costs a re-plan.

Nothing above changes and hand-editing still works: `Rounds` and `Replans` have
no flag and are written that way.

### `gates:` accounts for every gate, including the ones you skipped

```
gates:        quant-audit PASS · integration PASS · review skipped (no story to
              accept — human approved)
```

Name **every** gate the project declares under `verify` (§ 2), every run. A gate
that ran carries its verdict, and the verdict must match its Artifacts row. A
gate that did not run carries `skipped` and the reason. Each has its own trigger
and none is implied by the shape of the run, so a missing row is not by itself
wrong — **a missing row nobody *decided* on is.**

`check_report.py` reads **which** gates are owed from `phases.md`'s `## Phases`
verify rows, so the set below is this project's, not the script's. A project
declaring different gates is measured against its own. The triggers are the
profile's too; what follows is portfolio's, as an illustration of the shape.

| Gate | Accountable on a run that |
|---|---|
| `integration` | dispatched a build lane |
| `quant-audit` | changed mathematical substance — a formula, a derived number, a trust classification |
| `review` | carries a story whose criteria someone must accept |

`protocol-lint` judges the network's own files, so a project's profile does not
declare it and a delivery ledger does not mention it. It is owed by lint runs
in `<agenticRoot>/runs/` — over a network edit, or over a new project's
profile and packs at onboarding (`authoring.md` § "Linting a network edit"
and § "Adding a project").

**`pack-corrections.md` exists only when a correction applies.** Do not open
one to record that there was nothing to correct: a lane's own
`pack_corrections: - none` is already that record, in the artifact whose head
the count came from. The file is what triggers the close-out corrections order,
so a file written to say "nothing here" dispatches a lane to do nothing.

Record this in the ledger and not only in your close-out report. The report is
prose said once to a human and gone by the next run; the ledger line is read
back by `check_report.py <run_dir>/ --require-heads`, which matches it against
the Artifacts rows and fails close-out on a gate that quietly did not run.

### `next:` is what makes a run resumable

`status: DISPATCHING` says a run is mid-flight. It does not say *what to
dispatch*, so a session that ends at dispatch twelve leaves its successor
reconstructing intent from twelve artifact rows.

So `next:` carries the one action a fresh session would take, rewritten every
time you update the ledger:

```
next:         re-dispatch quant-audit to confirm CR-1's fix, then integration
```

One line, always current. When the run closes it becomes `next: none — CLOSED`.
The cost is a line per update; the alternative is re-deriving the plan from the
artifacts, which is the failure the ledger exists to prevent.

### Every unfinished run is shown to the human at intake

A ledger only helps if someone reads it again. At intake, list every `run.md`
in the project's `runs/` whose `status:` is not `CLOSED`, whatever request it
was opened for, and show each one to the human. Then do what they say:

- **resume it:** carry on from its `## Phases`, `## Artifacts` and `next:`;
- **drop it:** the human deletes the run dir. Cite a dropped run by id
  afterwards, as § "Closed runs are pruned" says;
- **leave it:** say so, and continue with the new request, unless the rule
  below holds it.

A run left unfinished and never mentioned again is the failure to avoid.

**A checkout carries one live run that has reached `build`.** Lanes' edits and
every gate command act on the working tree, so a second run building in the
same tree puts its edits under the first run's gates. A run is live while a
session is working it. A parked run is not: its work is on disk or on its
branch, and nothing is running.

When a left run has reached `build`, ask the human whether another session is
working it:

- it is live: this run does not build in this checkout. Tell the human to
  start it in a checkout of its own;
- it is parked: continue here.

The list covers this checkout's `runs/` only. A run in another checkout is not
on it.

### Closed runs are pruned

**Runs are local and never committed.** A run is the record for analysing the
network, not part of the product: the repo's `.gitignore` excludes
`agentic/runs/`, so no commit, yours or § 8's, carries one.
**A closed run is pruned once what it taught is in the protocol, the profile
or a pack.** A run earns its
disk while it is open, while its work is uncommitted, or while it is the
evidence for a change not yet made. After that it is a transcript of a
decision already encoded elsewhere. Pruning deletes it for good.

So **cite a run by its id, never by a path.** A commit message naming the run
ids it acted on is the durable form. A pack, a protocol file or a repo doc that
tells a reader to open a run artifact breaks the moment that run is pruned, so
the claim it supports has to stand on its own.

### `Open` holds what is still open

**A row leaves `Open` when it is absorbed.** Move it to `## Closed` with the
dispatch that absorbed it, and drop the `state` column — being in `Closed` *is*
the state. `CARRIED` and `OPEN` rows stay in `Open` until close-out.

Marking a row resolved and leaving it in place is the tempting alternative, and
it costs you the table: `Open` is re-read on every ledger update, so rows that
are done but still present are paid for again at every dispatch. Nothing is lost
by moving them — `Closed` keeps the trail, and the artifact `ref` points at
holds the detail.

**A row can also leave by being dismissed.** Not everything that lands in
`Open` needs a dispatch: a note about the run's own transient artifacts, a
finding a later lane showed to be wrong, an item the user waves off. Move it to
`## Closed` with `absorbed by` reading `dismissed — <reason>`. `CARRIED` means
the human is owed something after the run ends; a row nobody is owed anything
for is finished, and leaving it in `Open` to satisfy the close-out checklist
puts noise in the one table close-out is supposed to make readable.

**A `leftover` row is never carried.** A lane's `leftover:` or `remove:` line
(core § 3) becomes a row of kind `leftover`. Put its removal in the `scope` of
an order to a lane that edits the repo and has `Bash`: the next order that
fits, or one dispatched for it. The row leaves when the thing is removed, or
when the human says it stays. The run does not close while one is open, and
the removal is never handed to the human.

**A stale doc is not carried.** The `close` lane may report a doc or a pack
it could not correct because the path was outside its order's `scope`. That
row gets one more `close` order in this run, with the path in `scope`. Carry
it only when the edit needs the human's decision, or the request ruled it
out.

**One fact, one row.** The same finding reaches you twice — from the lane that
hit it, and from a later pass that notices it again. Before adding a row, check
whether `ref` already appears; if it does, update that row rather than appending
a second account of the same fact.

### Why `Open` and `Rounds` are tables

Because prose bullets grow and typed rows do not. Everything in this network
that holds its size holds it by having a schema: the report block has one and
lane reports stay between 25 and 81 lines. Structure, not discipline, is what
keeps an artifact small.

So: **one row per item, five columns, `one-line` under 120 characters.** If an
item needs more than that, the detail is already in the artifact `ref` points
at — the row is a pointer, not a record. `state` is `OPEN` or `CARRIED`
(surfaced to the human at close-out); an absorbed row is not a state, it is a
row that has moved to `## Closed`.

### Two field rules

**`status` takes the bare enum and nothing else.** Not
`BLOCKED (awaiting the human's epic decision)` — that is `status: BLOCKED` plus
`blocked_on: awaiting the human's epic decision`. A field that sometimes holds
an enum and sometimes holds a sentence cannot be read by anything, including a
future session of yourself resuming this run.

**`agentic_root` and `project_dir` are written once, resolved and absolute.**
Record `C:\projects\investments\.agentic`, not `../.agentic`, and
`C:\projects\investments\portfolio\agentic`, not `agentic`. Every `run_dir`,
`report_to` and `inputs` path is then built by appending to those recorded
strings, never by re-joining a relative fragment. Repeated relative-path
arithmetic across a dozen work orders is how a run ends up dispatching against
`C:\projects\investments.agentic\...` — one separator from correct, and silent.

---

## 2. Phases, not a route

A run is a set of **phases**. Each answers one question, is filled by a lane the
project names, and fires only when its trigger is true of *this* request.

| Phase | The question it answers | Fires when |
|---|---|---|
| `intake` | what was asked, and against which project | always |
| `ground-truth` | what is actually true in the repo right now | the run would otherwise build on an unchecked claim about the repo — a bug report, a findings document, an unfamiliar area |
| `framing` | should this happen at all, and where does it belong | the request changes what the product does |
| `specification` | what would make it done, in checkable terms | framing produced scope no approved statement of done covers |
| `design` | what contract does it commit to | the change crosses a contract boundary, or more than one build lane touches it |
| `build` | the change itself | anything that edits the repo |
| `verify` | is it right, by each gate's own criterion | per gate — the project declares each gate's trigger |
| `close` | reconcile, sweep the ledger, hand back | always |

**The phases are protocol; the lanes that fill them are not.** This file does not
know what your project calls its lanes, whether it has a mathematics gate, or
whether its unit of approved scope is a story, a ticket or an issue. Read
`<project_dir>/phases.md` at intake: it binds each phase to a lane, in
order, with the clause that decides whether that lane fires. It is yours alone —
no specialist lane reads it, which is why it is a file beside `project.md`
rather than a section inside it.

### A phase that does not fire is recorded, not skipped

Copy the project's table into the ledger's `## Phases` and put a verdict beside
every row — `satisfied — <nn>`, or `not triggered (<the clause that was false>)`.

That record is what a route name could not give you. `route: express` says a
short run happened. `framing — not triggered (defect in shipped behaviour, no
new user-visible scope)` says *which* question went unasked and on what grounds,
so a later reader can tell a decision from an omission — and so can you, three
dispatches later, when a lane returns something that makes the clause false.

It also removes the need for a route menu. A run where only `build` and its own
`verify` fire **is** the short route: nothing has to be named, claimed or
defended, and nothing has to void itself, because the clause that was false is
written down and is re-read every turn.

### A phase is ruled out by its trigger, not by your having done it

`not triggered` says the project's clause was evaluated and came back false. It
does not say the question got answered somewhere else. "The orchestrator read
the files this turn" and "the intake grep already located them" are the second
thing, and both are § 7 bending in the place it bends most easily: reading is
cheap, and the answer is usually right.

`ground-truth` is where that happens, so its admissible clauses are worth naming
outright. There are two:

- **a prior artifact already covers the area**, cited by path — that is
  "unfamiliar" being false, and the citation is what makes it checkable by
  someone who was not here;
- **nothing this run touches is in that area.**

Your own reading is neither. It is evidence about the trigger rather than a
substitute for the phase: needing ten files open to write one order is what "the
area is unfamiliar" looks like from the inside. Nothing here stops you reading —
§ 6 still requires every claim in an order to be sourced. It stops the reading
from being the reason a lane did not run.

### The order is a dependency, not a schedule

A phase may not run before the phases it reads from are satisfied or ruled out —
`design` reads `specification`'s output, `verify` judges `build`'s. That is the
whole of the ordering rule. Within it, a phase runs when its inputs exist, not
when its number comes up, and a run that revisits `design` because a build lane
contradicted it is re-planning rather than going backwards.

---

## 3. The control loop

You are not executing a plan. You are running a loop whose state is the ledger —
and the ledger, not your memory of what you intended, is what each turn reads.

Every turn:

1. **Read `run.md`.** `## Phases`, `## Artifacts`, `## Open`, `spent`.
2. **Take the earliest phase whose trigger is true and whose state is not
   `satisfied`.** Earliest by the dependency order in § 2, not by which one you
   find most interesting.
3. **If there is none, the phase is `close`.**
4. **If that phase carries a human stop the human has not given, stop and ask.**
   Do not dispatch past an unanswered decision; proceeding is deciding. The
   one exception is an order that only asks: a `ground-truth` order or a
   question back to the lane that wrote the artifact, dispatched at the stop
   so the human is asked about decisions rather than facts. Such an order
   settles nothing the human was going to rule on.
5. **Write the ledger before you spend** — `phase:`, `next:`, and the dispatch
   you are about to make.
6. **Dispatch exactly one order.**
7. **Record the head and absorb its output** — § 1 for the row, § 4 for what to
   open.
8. **Test the result against the plan**, and re-plan if it disagrees (below).

Then read `run.md` again. The re-read is not ceremony: it is what makes a
compacted, resumed or restarted session identical to a continuing one. Anything
you carry between turns that is not in the ledger will not survive the run, so
put it there or accept losing it.

### A stop ends with its question

The human sees the message your turn ends with. So at every stop, of any kind:

- Everything else the stop does comes first: its ledger writes, the orders
  step 4 permits, and telling the human what a command printed.
- Then end the turn with the question: what is being decided, your
  recommended answer and why. A stop that asks nothing, such as a failed
  readiness check, ends with what the human has to do.
- A closing line that says the run is paused, or points at a question asked
  above a tool call, is not a question. The human may never have seen the one
  it points at.

### Readiness is checked before the first build order

A profile may carry a `## Readiness` block in `phases.md`
(`authoring.md` § "Declaring readiness"): one command that exits 0 when the
environment the build lanes and the gates need is up.

- **When.** After the human's go on the build and before the first `build`
  order. In a resumed session, again before its first `build` or `verify`
  order: the environment does not survive a restart the way the ledger does.
- **Exit 0:** dispatch.
- **Anything else:** do not dispatch. Set `status: BLOCKED` with `blocked_on:`
  naming the command, tell the human what the command printed, and stop.
- **No block, or a run in which `build` does not fire:** no check.

Running it is not a lane's work (§ 7): it edits no file and judges nothing. It
is the check a lane would otherwise spend a dispatch to fail.

### Serial by default, and the exception is narrow

One order at a time, and you read its head before you write the next one. The
relay — naming an upstream artifact as a downstream lane's `inputs` — is the
highest-value thing you do, and it is only possible when the upstream head
landed before the downstream order was written. Two orders in flight against a
ledger that describes neither is how a contract note goes unrouted.

Two dispatches may overlap only when **all three** hold:

- neither reads a file the other writes;
- neither's `inputs` names an artifact the other produces;
- both are read-only, **or** the contract they both depend on is already settled
  and on disk.

In practice that is the read-only lanes early in a run. Everything downstream of
a contract is serial for the reason the contract exists. If you are arguing with
one of the three clauses, the answer is serial: the wall-clock saved is worth
less than one mismatch found at the integration gate.

### The budget is derived, and it is what ends an open-ended run

At intake, once `## Phases` is filled in, the budget falls out of it and of
the request:

```
budget:       7 — 5 triggered phases (build is 3 lanes) + 2 gates
spent:        0
```

**Derive it, do not pad it.** A budget with slack in it is one a run can only
come in under, which makes the number unfalsifiable in exactly the direction
that matters: a run that lands inside its padding leaves a ledger that cannot
say whether the model was calibrated or the slack absorbed the miss.
One dispatch over an honest estimate costs a `## Replans` row, and that row is
the measurement. Buying it off in advance is paying to learn nothing.

**A dispatch the request itself orders is counted.** The human's request may
name one: a prototype to look at, or a gate run again before the pull request
is ready. It is no `## Phases` row, and it still belongs in the intake number.
Counting it is not padding. Padding is slack for what might happen; this is
work the run was told to do on its first line.

Increment `spent` on every dispatch. **At `spent == budget` you do not dispatch
again until you have written a `## Replans` row** saying what the estimate missed
and what the new budget is — in the `change` cell, as `budget 7 → 10`, because
the first row's *old* value is the only surviving record of what intake derived.

**At twice the original budget, stop and hand back to the human** regardless of
how close the work feels. Original, not current: a ceiling read off the
re-planned budget rises with every re-plan, so it recedes exactly as fast as a
run approaches it and is never reached. If the human rules that it goes on, that ruling is written to `decisions.md` like every other
human ruling — `check_report.py` will not close the run without it.

A route name was chosen before the run knew anything, from a menu of guesses
about shape. A budget is derived from which triggers actually fired, which is
evidence, and it is falsifiable at close-out: `spent` against `budget` measures
the estimate, and it is the only number in the ledger that says whether the
phase model is calibrated for this project yet.

### A gate that fails routes; it does not stop the run

No gate can dispatch, so every `FAIL` becomes work only if you make it work.
The route is one shape for all five of them:

1. **One change request per blocking finding**, at `<run_dir>/cr/CR-<n>.md`,
   in the shape core § 5 gives. `tech-lead` writes its own and hands you the
   paths; for `quant-audit`, `ux-review`, `reviewer` and `protocol-lint` the
   file is yours
   to write, and its body **points at the gate's finding rather than restating
   it** — you did not find it, and your words carrying its authority is the
   relay rule's own failure case (§ 5).
2. **Dispatch the lane that owns the file**, scope fenced to that finding, with
   the CR path in `inputs`. Not the lane that raised it, and not a lane that
   merely touches the area. If the agent that did the original work can still
   be resumed (`SendMessage` to its id), prefer that to a cold dispatch: it
   keeps the context the fix needs and does not re-bind. The same holds for any
   order sent back to the lane that wrote an artifact, such as a `grill-plan`
   lane-gap order. It is still a new slot with its own `report_to`, Artifacts
   row and head.
3. **Write the `## Rounds` row before dispatching, not after** — the count is
   the cap, and a count written afterwards is a count that reflects what
   happened rather than what was allowed. A fix that arrives through a re-plan
   instead of a CR is still a round for the finding it fixes; otherwise the cap
   never applies. **A third round on the same finding is not dispatched.** It
   means the request is unclear or the design is wrong: re-plan, and take it to
   the human.
4. **Re-run that gate.** That one. The others judged work nothing has touched,
   and their verdicts stand. § 8 says which gates run again after the default
   branch is merged into the run's branch.

Non-blocking findings follow core § 5: they do not hold the slice, and reach the human through an `Open` row.

### Re-plan on evidence, and version it

Four things a plan cannot absorb silently. Any one of them is a re-plan:

- a head returns `BLOCKED` for a reason that is not a missing input;
- a lane's result **contradicts** something the plan or an earlier artifact
  asserted — contradicts, not merely adds to;
- a phase recorded as `not triggered` turns out to be triggered;
- `spent` reaches `budget`.

Re-planning is three actions in one edit: bump `plan:` to the next version,
append a `## Replans` row (`plan | because | change`), and say what changed to
the user before the next dispatch. An unversioned re-plan is indistinguishable
from drift — the ledger shows a run that did something other than what it said,
with nothing recording the moment anyone chose that.

### A resumed session is the same session, or the ledger failed

Compaction is not an exception the loop handles; it is the case the loop was
designed around. A session that restarts mid-run reads five fields and two
tables and is where it left off:

`status` says whether the run is mid-flight. `blocked_on` says what would
restart it. `next` says the one action to take. `spent` says what has been paid.
`## Phases` says what is left, and `## Artifacts` says what already ran.

Two consequences worth writing down because both are silent when broken. A
`pending` row for a lane that already ran means a resume dispatches it twice —
which is why the row is written when the head returns, not at the end. So a
resumed session first compares the `<nn>-head.txt` files in the run dir with
`## Artifacts`: a head file with no row is a lane that ran, and it gets its
row and its routing before `next:` is acted on. And
`next:` on a `CLOSED` run must read `none — CLOSED`; a closed ledger still
naming a dispatch is an instruction to a session that has no other way to know
the run is over. Both are checked at close-out.

### The loop ends when every phase is accounted for

Not when the work feels finished. `close` is reachable when every `## Phases` row
reads `satisfied` or `not triggered (<clause>)`, every gate in `gates:` carries a
verdict or a reason, and every remaining `Open` row is deliberately `CARRIED`.
Those three are the termination condition; the skill's close-out checklist is how
you discharge it.

---

## 4. Reading discipline: heads, briefs, and named sections

Your context is the scarcest resource in a run and the only one every dispatch
spends. Protect it deliberately.

**An agent returns a `REPORT HEAD` (core § 4), not a report.** The head carries
status, verdict, verification and the counts. That is enough to decide the next
dispatch in most cases.

Open the artifact only when a count tells you there is something to route, and
open only that part:

```bash
# route the contract notes without reading the rest
sed -n '/^contract_notes:/,/^[a-z_]*:/p' <run_dir>/04-backend.md
```

**Planning artifacts are read by their brief.** `product`, `ux`, `design`,
`story` and `quant` RESEARCH produce artifacts far longer than the report block — a plan and
its stories run to hundreds of lines, and perhaps thirty of them are routing
decisions you act on. Every such artifact carries, directly below its report
block, a `## Orchestrator brief` of at most 15 lines. Read the brief. Read the sections the brief names, if you
need them. Do not read the document.

**This is safe because the brief is checked for completeness, not just length.**
`check_report.py` fails an artifact whose brief does not name every section
below it. Reading every line is what would otherwise guarantee you saw every
story; the check is what guarantees it instead, so routing from a brief the
validator has not passed gives you neither guarantee.

The sections you skip are not lost — they reach the lane that needs them as an
`inputs` path with a `§ section` suffix, which is the entire point of the relay
rule: you can name a section of a plan you have not read yourself, and the
engineer who needs it reads the specialist's own words rather than your summary.

### Validate every artifact, derive every head

**Every artifact gets checked before you route from it. Every dispatch, every
lane, whether or not that lane has `Bash`.** Who runs the check depends on
where the head comes from:

- **The handback hook saved `<run_dir>/<nn>-head.txt` at this hand-back** —
  it saves a head only after the artifact check and the head check have both
  passed. That is the check: do not run it a second time. Leave the file as
  it is. Do not transcribe or derive over it: that rewrites a head the hook
  has already measured, and `--emit-head` replaces the lane's headline with a
  placeholder.
- **A resumed session finds a head file for a slot with no Artifacts row** —
  you cannot tell who wrote it. Validate it against the artifact with
  `--head` before you route from it.
- **A lane returned a head and no file was saved** — transcribe it verbatim into
  `<run_dir>/<nn>-head.txt`
  and validate it against the artifact with `--head`. Transcribing is not
  deriving: the file is a copy of
  a claim until the script has measured it against the document.
- **A lane returned no head, or the check rejects the one it did** — derive it:

  ```bash
  python <agenticRoot>/scripts/check_report.py <run_dir>/<nn>-<lane>.md --emit-head > <run_dir>/<nn>-head.txt
  ```

  Then paste the lane's `headline` over the placeholder the script leaves in
  angle brackets — it is the one line the script cannot produce and the lane
  can. Everything else comes from the artifact.
- **The artifact itself fails the check** — the lane is not closed, and
  nothing about it is routable. Deriving a head fixes nothing here:
  `--emit-head` counts whatever the broken file holds.
  - Do not write `<nn>-head.txt` and do not edit the artifact yourself; it is
    the lane's writing, and a report you corrected is no longer its report.
  - Write the slot's Artifacts row with status `INVALID`.
  - Re-dispatch the lane as the next slot. Quote the validator's output in the
    order and pass the failed artifact as an `inputs` path, so the retry
    re-files findings rather than redoing the exploration.
  - The retry costs a unit of budget, as a `LOST` retry does.

**The head is a file, not a paragraph in your ledger.** A run whose `<nn>-head.txt`
is missing has an Artifacts row backed by nothing: the row says `DONE` and the
evidence for it was never written down. Close-out cannot audit what is not on
disk, and `close`'s `--require-heads` sweep will fail on it.

**The check is not scoped to the shell-less lanes.** It is tempting to read it
that way — a lane with `Bash` was told to validate its own artifact, so its head
looks already-earned — but "the lane was supposed to" is not a measurement. A
lane that skipped its own check returns a head indistinguishable from one that
passed, and a head you transcribed into a file is still that lane's claim about
its own work. A file the hook saved is the measurement. Where the hook saved
none, one command is the entire cost of not having to trust the claim. Writing
`<nn>-head.txt` yourself and moving on without running the validator is the
same omission as not writing the file at all — you have recorded the claim and
skipped the measurement.

Checking a head by eye is the alternative, and it does not work: it asks a model
to count list items and slice a string to an exact length. A mismatch costs a
full artifact read — the read the head exists to avoid — where deriving one
costs a single Bash call. That arithmetic does not change for a lane that has a
shell, which is why this applies to all of them.

**If a head is missing, malformed, or its counts disagree with the artifact**,
that lane is not closed. From a shell-less lane, derive it as above and carry
on — a mismatch there is expected and is not a finding. From a lane that has
`Bash`, it is: that lane was told to derive its head and typed one instead, so
re-dispatch it, or read the artifact in full and say in the ledger that you did.
Do not infer the head in either case.

**A `detail` mismatch is never cosmetic.** `verification.detail` is the evidence
behind a `PASS`, and the head must carry it verbatim. When the two disagree, the
validator names the character they diverge at — read that, then decide. The
reading to distrust is "a dash or encoding quirk, cosmetic": both sides open
identically in that case *and* in the case where a lane abridged its own
evidence line, which is precisely what putting `detail` in the head exists to
catch. The diverging character tells you which one you have. Nothing else does.

---

## 5. The relay rule: paths, not prose

You carry the producer's brief, the tech lead's plan and every change request
between lanes, because fan-out here is one level deep by design: no lane holds
the `Agent` tool, so coordination stays with you, where the ledger is. (Claude
Code itself now lets subagents nest; the network declines that, because
coordinating through a lane that cannot see the ledger is the failure the
ledger exists to prevent.) If you carry them as
summarised text, the specialist works from your paraphrase rather than the
specialist judgment that produced it — and under context pressure, summarising
is exactly what happens.

So: **an `inputs` line names a path, never a quotation.**

```
inputs:
  - <project_dir>/runs/2026-08-20-sector-drawdown/03-technical-plan.md   § contract
  - <project_dir>/runs/2026-08-20-sector-drawdown/cr/CR-2.md
```

Not `inputs: - "the tech lead said the field should be nullable"`. The receiving
agent reads the file. Verbatim becomes a property of the filesystem instead of a
hope about the model.

A `§ section` suffix is encouraged — it tells the receiver which part of a long
document its order actually depends on, and it is the mechanism that lets you
name a section of a plan you have not read yourself.

The one exception: `goal` and `non_goals` are your own words, and should be.

### The human's ruling is a path too

Every judgment in a run reaches the lane that needs it as a file — except the
most consequential one. A human stop produces a decision in the chat, and the
chat is not a path, so it reaches the next lane the one way the relay rule
forbids: as your restatement of it.

What that costs, in a story lane's own `risks` block: *"this story assumes the
work order's framing of the human's ruling is accurate — I did not see a
separate signed ruling document, only the work order's own restatement of the
producer's brief's two open items as resolved."* The lane was right to flag it,
had no way to check it, and drafted against the paraphrase anyway.

So **write the ruling down before the next dispatch**, in
`<run_dir>/decisions.md`:

```markdown
# Decisions — <run-id>

## D-1 · framing · 2026-09-11
open decision:  epic placement — new Risk-tab epic, or Backlog sibling?
raised by:      02-delivery-brief.md § Open decisions (a)
ruling:         "no epic, keep it a one-off toggle"
by:             the human, in session
```

One entry per decision the human actually resolved, the ruling in **their
words**, and the artifact and section that raised it. An item from
`grill-plan`'s assumed list that the human let stand is resolved too, by not
objecting: its entry reads `ruling: not objected (assumed list, round <n>)`
and `by: the human`, and carries the recommendation it accepted in
`open decision:`. Then every downstream
order names `decisions.md § D-1` in `inputs`, the same as any other input.

This costs a paragraph per stop and closes the last place where a lane works
from your summary of someone else's judgment. It is also the only record that
survives the session: a run resumed after a compaction has the ledger, the
artifacts and — without this — no idea what the human said.

---

## 6. Writing a work order

The shape is in core § 2. What the core does not say, because only you write
one:

- **`scope` is a fence, not a hint.** Write it as paths, not intentions.
- **`goal` states an outcome.** "Cover the sector-drawdown engine's withheld
  path" — not "add three tests to test_drawdown.py".
- **`non_goals` is where you spend your effort.** It is the field that prevents
  scope creep, and the one people skip.
- **One lane per order.** If an order needs both a schema and a component, it is
  two orders with a dependency.
- **An order is a file, `<run_dir>/<nn>-order.md`**, and the dispatch names
  its path. A gate or a resumed session can then read what the lane was asked.
- **The dispatch text binds nothing the file does not say.** A branch or a
  file list given only there is an order that no record holds.
- **An order that owes tests names its test targets** (core § 2) in
  `definition_of_done`, copied from the design plan's `test_targets`. With no
  design plan, name none: the lane picks them.
- **A gate that judges test targets gets their source as an `inputs` path**:
  the design plan, or with none the report whose `handoff` names them.
- **A test tied to a source change goes in the order of the lane making that
  change**, and that order's `scope` covers the test paths.
- **A `test` order is for tests-only work**: pruning, test infrastructure, a
  flaky test, backfill, or a piece the design plan gives the test lane.
- **`agentic_root:` is the absolute path**, copied from the ledger header.
  Lanes that resolved a relative one went looking for `PROTOCOL.md` inside the
  project repo.
- **Name `inputs` by path and section**, per the relay rule above. You may name
  a section of a document you have only read the brief of.
- **Every factual claim in the order is sourced.** An order asserts things about
  the repo — this file has that shape, this spec covers that path, this module
  already does X. Each one is either something you read this turn, or something
  a path in `inputs` says, or it does not go in the order. Write what you do not
  know as a question for the lane, not as a premise for it.

**If you need a claim and have neither, that is the `ground-truth` trigger.**
The phase exists for this and nothing else. Skipping it on the strength of an
intake grep is how an order comes to assert that a file "still asserts the old
DOM shape" when the file does not exist: the lane repeats the claim in its
handoff, the next lane spends its `risks` block disproving it, and the run
carries an `Open` row about its own work order to close-out. Nothing ships
wrong; three lanes pay for one sentence. An unverified claim reads exactly like
a verified one,
which is why it has to be sourced where it is written rather than caught where
it hurts.

**A claim that only running something can settle** (what a package really
does, a scratch script) is a `recon` order to `reviewer` in `CHECK` mode,
because `scout` cannot run anything. This holds whatever agent the profile's
lane map names for `recon`: the map names the default, and this is the one
case it does not cover. Never a `general-purpose` agent: it has no definition,
so it binds to nothing and the ledger cannot check its model.

---

## 7. Never do a lane's work yourself

**What the main session writes.** Only the run dir: `run.md`, `decisions.md`,
`pack-corrections.md`, `cr/CR-<n>.md`, the `<nn>-order.md` files (§ 6),
`00-requirement.md` (the request copied whole, for an order's `inputs`), the
`<nn>-head.txt` files, `tracker.md` and a `<nn>-check-log.txt` (§ 8), and any
acceptance evidence the project's `phases.md` assigns to the main session.
Every other edit to the bound repo or the network is a work order. So is a
removal a lane names (core § 3): it is never your edit, and never the human's
task.

**Git and tracker writes.** § 8 says when you make any, and its limit.

Doing it always looks cheaper in the moment, and the result is frequently good,
which is what makes it dangerous. A run that answers its own request in the main
session has no scope fence, no capability pack, no gate, no artifact and no
ledger entry — and it teaches, by succeeding, that the network is ceremony.

`dispatched: 0` is a disclosure, not a result. Say it out loud at close-out.

---

## 8. The tracker

A project opts in by giving its `phases.md` a `## Tracker` block
(`authoring.md` § "Wiring a tracker" has its shape). No block means no
tracker: you make no git or tracker write, and the human commits. Nothing else
in this section applies to such a project.

**What the block grants you, and nothing more.** Create the run's branch,
commit to it, merge the default branch into it and push it; open, update and
comment on its pull request; create,
edit, label, link, comment on and move issues on the declared board. Those
writes record the lanes' work; they never replace a lane's edit. You are the
only writer: no lane is granted the server's tools or makes a git write.

**The branch exists only once `build` has fired.** In a tracked run where it
did not, you make no commit and no push, and whatever the `close` lane edited
stays uncommitted for the human; the close-out report says so.

**The tree is the evidence of another live run.** § 1 gives a checkout one
live run that has reached `build`. You cannot see another session, so check
the tree:

- Before you create the branch: if `git status` shows edits no lane of this
  run made, tell the human first. A new branch would carry them along.
- Before every commit: the current branch is this run's. If it is not, another
  run moved the tree. Make no git write, and stop for the human.

**The branch is cut from the remote default branch.** Fetch, then create it
from the remote-tracking default branch (`<remote>/<default>`). Do not check
the default branch out first: a second checkout cannot hold it, and a local
copy may be behind.

**Take the default branch before `close`.** Before you dispatch the `close`
lane, fetch. If the default branch has moved since the branch was cut, merge
it into the run's branch, so the lane that edits docs and packs edits them as
they now stand.

| The merge | What you do |
|---|---|
| clean, and it changes no file a lane of this run changed | commit and push it. The run's gates stand |
| clean, and it changes a file a lane of this run changed | commit and push it, then every gate that read that file runs again |
| conflict in a doc or a pack | put the conflicted paths in the `close` order's `scope`; the lane resolves them, then you commit |
| conflict in code or tests | re-plan: a work order to the build lane that wrote them, then every gate that read what the resolution changed runs again |

A conflict is never your edit (§ 7).

**What a gate read, for this merge, is the files this run's lanes changed.**
That is how `gates.md` § 4's "until something touches what they read" applies
here. The rest of the tree belongs to the repo's mechanical gate on the pull
request (`gates.md` § 3), which tests two runs' work together. Where the host
runs none, say in the close-out report that the merged result was not tested.

**The host's check is a gate you read, where the block names one.** The
block's `check` row names the check the host requires on the pull request and
the lane a red one goes to. No row means no read, and nothing below applies.

- **When to read.** When the lane the row names has passed, and again each
  time a later lane returns, unless the head commit already has a verdict.
- **Send the read in the same response as that head's ledger call** (§ 1).
- **Never wait for it, and never read after the run's last push.** A check
  that is still running, or not yet listed for the head commit, is no verdict:
  go on.
- **Only the head commit's check counts.** A verdict for an earlier commit
  says nothing about the head.
- **A verdict goes on the ledger's `gates:` line** as
  `check <name> PASS (<short sha>)` or `check <name> FAIL (<short sha>)`. Each
  later verdict replaces it.
- **Red: read the failed job's log first, where the row names a log tool.**
  Save the lines that state the failure, verbatim, as `<nn>-check-log.txt` in
  the run dir, `<nn>` being the slot of the order that follows. A lane given
  only the job's name re-runs whole suites to guess which test failed.
- **Red is a finding no lane has stated yet.** Dispatch the lane the row
  names to reproduce it in the working tree: the failing job's name goes in
  the order and the saved file in its `inputs`. Its `FAIL` routes like any
  gate's (§ 3).
- **No log tool, a call that fails, or a log that states no failure:** the
  order says so, and the lane works from the job's name.
- **A red check the lane cannot reproduce stops the run.** Stop for the human
  with the pull request's URL: a failure only the host shows is not yours to
  diagnose.
- **Close does not wait.** The pull request is marked ready whatever the
  check's state, and `gates:` keeps the last verdict read, green or red.
- **A run that read no verdict** records `check <name> skipped (not read)`.
- **The close-out report** names the commit the last verdict was for, and says
  that the final commit's check was not awaited.

A read, of the check or of its log, is not a dispatch and costs no budget. The
order that reproduces a red check is one.

**Every tracker and pull-request call goes through the MCP server the block
names**, as `mcp__<server>__*` tools; the repo's deny list removes the host's
CLI. The server is how a project swaps or adds a tracker without touching this
file. Branch, commit and push act on the working tree, so they run `git` under
`Bash`.

**The server is checked at intake.** If the block names a server and no
`mcp__<server>__*` tool is in your session, the run does not start: say which
server is missing and stop. A run that discovers it at its first write has
already spent a human stop it cannot record.

**Hard limits, whatever the request says:**

- You never merge a pull request, push to the default branch, force-push,
  delete a branch, or run `git rm` or `git mv`.
- You never re-run or cancel a check on the host, and never start one by
  hand. A check your push starts is the host's.
- You commit only what lanes in this run changed, and the merge commit this
  section orders before `close`, which also carries the default branch's
  changes. Stage the paths the lanes' artifacts name, a removed path like any
  other; anything else `git status` shows goes to the human, not into the
  commit.
- You never set a status the block reserves for the human.
- No secret, token, email, personal data or local filesystem path goes into an
  issue, comment, branch name, commit message or pull request.
- The host's branch rules are the enforcement and the repo's permission deny
  list a second layer. These limits hold where both have a gap.

**`tracker.md`** is the run's record of what it touched on the tracker, so a
resumed session finds them without searching:

```markdown
# Tracker — <run-id>
issue:   #<n> <url>        the issue this run delivers
created: #<n>, #<n>        every issue this run created, or none
branch:  <name>            or none, until build
pr:      #<n> <url> draft | ready, or none
```

The ruling that lets `build` start still goes to `decisions.md`; `tracker.md`
holds identifiers, never a decision.
