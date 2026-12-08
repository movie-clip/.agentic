<!-- CORE. Every agent reads this file and nothing else by default.
     Role-scoped rules live in protocol/*.md — see the table below.
     One rule, one home: these are partitions, not copies. -->

# Agentic protocol — core

Read this in full. It is short on purpose.

Then read **your extension**, and only yours:

| Your role | Also read |
|---|---|
| orchestrator (main session) | `protocol/orchestrator.md` |
| `tech-lead`, `reviewer`, `quantitative-researcher`, `designer` in UX-REVIEW mode | `protocol/gates.md` |
| `protocol-linter` | `protocol/gates.md` **and** `protocol/authoring.md` |
| `docs-engineer`, on a close-out order | `protocol/packs.md` |
| every other lane | nothing else |
| authoring a new agent or pack | `protocol/authoring.md` — the rules you write to |

Reading an extension you were not sent to is not a violation, it is just cost.
Skipping yours is a violation.

---

## 1. Binding

Every specialist agent, as its **first action**, before reading any source file:

1. Find `.agentic.json`. Start at cwd and **walk up** until you find it or reach
   a filesystem root. cwd is not necessarily the repo root.
   ```json
   { "agenticRoot": "../.agentic", "project": "portfolio", "projectDir": "agentic" }
   ```
   `agenticRoot` and `projectDir` are relative **to the directory containing
   `.agentic.json`**. Resolve both against that directory, not against cwd.
   When your work order carries `agentic_root:`, that absolute path is
   `agenticRoot`; use it rather than resolving one.
   `agenticRoot` is the network: protocol, agents, scripts. `projectDir` is
   this project's own folder, inside its repo: profile, packs and runs.
   `.agentic` itself carries an `.agentic.json` naming only `agenticRoot`.
   It is not a project, and the only lane dispatched from it is
   `protocol-linter`, whose bind reads no profile.
2. Read `<agenticRoot>/PROTOCOL.md` — this file, in full.
3. Read your extension from the table above, if you have one.
4. Read `<projectDir>/project.md` — **the `## Index` block
   first**, then the sections it names as always-read, then any section your
   order touches.
5. Read `<projectDir>/capabilities/<your-lane>.md` the same
   way: index first, then the sections your order touches.
6. Only then start work.

No `.agentic.json` above cwd → **stop and report `BLOCKED`**. Do not guess the
project layout; a specialist working from inference is the failure mode this
network exists to prevent.

**On steps 4 and 5.** Packs and profiles are indexed so you can read what your
order needs instead of everything. Read a section you were unsure about rather
than skipping it — the cost of one extra section is trivial next to acting on a
convention you never saw. What is not acceptable is inventing a convention you
did not read.

Your pack and the repo's own docs (`CLAUDE.md`, `docs/`) overlap. The pack is
agent-facing and carries friction the repo docs do not record; the repo docs are
richer on the code itself. Read the pack first, and when they disagree on a
*fact about the code*, trust the code — then emit a `pack_corrections` entry.

---

## 2. Shape 1 — the work order (what you receive)

```
WORK ORDER <run-id>/<nn>
lane:        product | quant | recon | story | ux | design | backend | frontend | test | docs | quant-audit | integration | ux-review | review | protocol-lint
mode:        <producer: FRAMING | STORY; tech-lead: DESIGN | INTEGRATION; quantitative-researcher: RESEARCH | AUDIT; designer: UX | UX-REVIEW; reviewer: CHECK>
agentic_root: <absolute path of agenticRoot>
run_dir:     <projectDir>/runs/<run-id>
report_to:   <projectDir>/runs/<run-id>/<nn>-<lane>.md
story:       <path to story file, or NONE>
tickets:     <T-x.y.z, ...  or NONE>

goal:        <one sentence, outcome not method>

scope:
  - <file / dir / glob this order may touch>

inputs:
  - <path — a path, never a quotation>

definition_of_done:
  - <checkable statement>

non_goals:
  - <thing an eager agent would do that it must not>

verification:  <exact command(s) to run, or NONE if read-only>
```

What the fields bind you to:

- **`scope` is a fence, not a hint.** Anything outside it means stop and report,
  not proceed. Your `report_to` path and the run dir are in scope implicitly;
  nothing else under `<agenticRoot>` or `<projectDir>` is. A lint run has no
  `<projectDir>`: its `run_dir` is `<agenticRoot>/runs/<run-id>`.
- **`inputs` are paths. Open them.** They are named rather than quoted so that
  you read the specialist's own words instead of the orchestrator's summary.
- **An `inputs` line that names sections with `§` asks for those sections**,
  not the whole file. Read further when your work needs it. Where your agent
  file tells you to read an input in full, the agent file wins.
- **Find a named section by listing the file's headings with one `Grep`.**
  Where a name matches no heading, read the file whole.
- **`non_goals` are binding.** They name what an eager agent would do anyway.
- **`verification` is the command you must actually run**, not a description of
  one.

### Test targets

A **test target** is one behaviour and the interface a test calls to prove it.
Tests are owed for test targets, not for every acceptance criterion: the
acceptance review accepts a criterion by reading the code.

A behaviour is a test target when it is one of:

- a numbered project guardrail, or a rule the testing pack lists as always
  covered
- logic with branches: a calculation, a parser, a rule over states
- a user journey the project lists
- a bug that reached the default branch: one test, which fails on the bug

Wording, markup order, style text, and config or source text are not test
targets. Two cases win over that: a project guardrail fences them, or an
acceptance criterion itself asks for the test.

The design plan lists a run's test targets, and an order names the ones its
lane owes in `definition_of_done`. With no design plan, the lane that owes
tests picks them by this list and names them in `handoff`.

---

## 3. Shape 2 — the report artifact (what you write to `report_to`)

The full report is a **file**, not a message. Write this block to the
`report_to` path named in your order.

```
REPORT <run-id>/<nn>
status:      DONE | PARTIAL | BLOCKED | REFUSED
verdict:     PASS | FAIL | CHANGES_REQUESTED | NONE

changed:
  - <path> — <what changed, one line>

verification:
  command:   <what you ran>
  result:    PASS | FAIL | NOT_RUN
  detail:    <failure summary, or the counts on pass>

contract_notes:
  - <any schema / type / doc that now needs a matching change elsewhere>

pack_corrections:
  - <pack file> — <the false premise, and the exact replacement wording>

handoff:
  - <what the next lane needs: fixture names, prop shapes, route paths>

skill_calls:
  - <skill> — called | not called, <one-line why>

risks:
  - <anything you were unsure about, or a guardrail you had to interpret>
```

Every agent is granted `Write` for **exactly one purpose**: this artifact, under
the `run_dir` your order names. Read-only lanes (`scout`, `producer` in FRAMING mode,
`quantitative-researcher`, `tech-lead`, `designer`, `reviewer`,
`protocol-linter`) writing
anywhere else — including any other file in the bound repo — is a protocol
violation, not a judgment call. One exception: `reviewer` in `CHECK` mode may
write throwaway files in the OS temp directory to run the claims it was sent.

### Bullet discipline

One fact per bullet. The orchestrator routes bullets individually, so a
700-character bullet carrying four facts cannot be routed to four lanes.

| lane | target | ceiling |
|---|---|---|
| gate lanes — `integration`, `ux-review`, `review`, `quant-audit`, `protocol-lint` | 300 | **400, enforced** |
| `recon`, `quant` RESEARCH | 400 | 600, advisory |
| everything else | 300 | 400, advisory |

**The ceiling blocks on a gate lane and advises everywhere else.** A gate's
bullets are *routed*: a finding becomes a change request, a `BLOCKING` item
becomes a dispatch. One that cannot be handed to a single lane is a structural
problem there, and only there — elsewhere a long bullet is read by a human in
context.

**`recon` and `quant` RESEARCH get more room** because a bullet there carries a
claim plus the `file:line` that proves it, and the citation is the point.

A bullet that needs a paragraph is several bullets. If it genuinely needs a
paragraph — a worked example, a table, a diff — put that below the block in a
named section, keep the bullet to the one-line fact, and **end the bullet with
`see § <section name>`**. The moment you add a section you also owe the artifact
a `## Orchestrator brief` naming it (§ 4); that is not a special case, it is the
same rule, and it is what keeps the section from being invisible to routing.

---

### When the order and your capability pack disagree

Your order is written by the orchestrator, which has less domain context than
your pack. So:

- **A numbered project guardrail wins, always.** An order that requires breaking
  one gets `status: REFUSED` naming the guardrail. This is not a judgment call.
- **A pack *convention* does not block the order.** Do what the order says, set
  `status: PARTIAL`, and name the conflict in `risks`: which pack rule, what the
  order asked, and what you did. The human decides which was right.

Silently following the order is the failure to avoid: a conflict nobody
downstream can see is a conflict that gets built on.

### Removing and renaming files

Remove or rename a repo file only where your order's `scope` covers the path
and the work needs it. Do it in the working tree and list it in `changed`:

```
changed:
  - docs/product/stories/US-24.12-<old>.md — removed, now US-24.12-<new>.md
```

- Make no git write for it: no `git rm`, no `git mv`. The removal shows in the
  diff like any other edit.
- With no `Bash` you cannot remove a file. Name it in `handoff` as
  `remove: <path>`, and the orchestrator sends it to a lane that can.
- Leave no tombstone file that redirects to the new one.

### Leave nothing behind

What you create and do not list in `changed` is yours to remove before you
report: a scratch database, a container, an image, a server you started, a
throwaway file in the repo or outside it.

- Something a later step still needs stays. List it in `handoff` as
  `leftover: <what and where> — remove with: <exact command>`.
- Beyond the repo files your `scope` covers, remove only what this run
  created, by its exact name: your own, or a leftover your order names.
- Never remove a database, a volume or a service the project keeps between
  runs, or anything that belongs to another checkout.
- What the project's own build and test commands write, and git ignores, is
  not a leftover.

## 4. Shape 2H — the report head (what you *return*)

**Your final message is not the report.** It is the head: a fixed-size summary
whose job is to tell the orchestrator whether it needs to open the artifact, and
which part.

End your run with exactly this block and nothing after it:

```
REPORT HEAD <run-id>/<nn>
artifact:    <the absolute report_to path you wrote>
status:      DONE | PARTIAL | BLOCKED | REFUSED
verdict:     PASS | FAIL | CHANGES_REQUESTED | NONE
verification: PASS | FAIL | NOT_RUN
detail:      <verification.detail, verbatim, first 200 characters>
changed:     <integer — number of `changed` bullets>
contract_notes: <integer>
pack_corrections: <integer>
handoff:     <integer>
skill_calls: <integer>
risks:       <integer>
blocked_on:  <one line, only when status is BLOCKED or REFUSED; otherwise omit>
headline:    <one sentence, under 200 characters, outcome not method>
```

The counts are the point. They are how the orchestrator knows, without reading
1,000 lines, that this lane produced two contract notes it must route and no
pack corrections. A count that disagrees with the artifact is worse than no head
at all — it causes work to be silently dropped.

`detail` is in the head for a different reason, and it is the one field here
that is not about cost. `verification: PASS` is a claim; `detail` is the
evidence — "802 passed" against "802 passed, 4 skipped, 1 xfail". If the head
carried only the verdict, then "DONE on work that ran a command and misread its
own output" would become uncatchable, because nothing would give the
orchestrator a reason to open the artifact.

**Derive the head. Do not type it.** This is a rule, not a preference:

```bash
python <agenticRoot>/scripts/check_report.py <report_to path> --emit-head
```

Fill in only what the output leaves in angle brackets — `headline`, and
`blocked_on` when the status is `BLOCKED` or `REFUSED`. Every other line comes
from the artifact and must arrive unretyped.

A head is a count of list items and a string sliced to an exact length. Those
are the two things a model cannot do reliably by inspection, and no wording
fixes that. The script counts; the lane judges.

Lanes with no `Bash` (`scout`, `docs-engineer`) cannot run this,
and are not asked to. Every artifact and every head is checked before the
orchestrator routes from it — `protocol/orchestrator.md` § "Validate every
artifact, derive every head" — including for lanes that do have `Bash`,
because a lane's own check is something it was told to run, not something you
can see it ran. Where the hooks are wired, both checks happen earlier and
mechanically: the artifact on every write, the head when you try to finish —
which you cannot do on a head that disagrees with its artifact, you are held
and handed the derived one. Where the hook saved no head, the orchestrator
runs the check. Write the head as described above regardless. A hook is local
configuration and the protocol is not; a lane that assumes an enforcement it
cannot see is the failure this section exists to prevent.

**Why the head and not the body.** The orchestrator's context is the scarcest
resource in a run, and it is the one thing every dispatch spends. A body
returned in full is paid for twice: once written to disk, once again in the
coordinator's window, where most of it will never be routed anywhere. The head
is the reference; the artifact is the content.

### Artifacts with a body beyond the block

Planning lanes (`product`, `ux`, `design`, `story`, `quant` RESEARCH) produce
artifacts far longer than the report block — story sets, technical plans,
metrics inventories. Directly below the report block — never above it; the
block's `REPORT` line is always the artifact's first — those artifacts
**must** carry:

```markdown
## Orchestrator brief
<15 lines maximum. What a dispatcher needs to route from this document:
 the decisions taken, the lane split, the named sections below and what
 each contains. Not a summary of the reasoning — an index with verdicts.>
```

The orchestrator reads the brief and the sections the brief names. It does not
read the document end to end, and it does not need to: the sections that matter
downstream travel as `inputs` paths to the lanes that will actually use them.

---

## 5. Shape 3 — the change request (what a gate's finding becomes)

A gate that fails owes the owning lane one change request per blocking finding,
written to `<run_dir>/cr/CR-<n>.md`. It is the only artifact in a run that is
neither an order nor a report — it is a finding, addressed — and it lives here
rather than in the gate extension because all three roles meet it: gates write
them, the orchestrator relays them, and every build lane receives them.

```
CHANGE REQUEST CR-<n> — <run id>
lane:        <the lane that owns the fix>
severity:    BLOCKING | SHOULD_FIX
round:       <n> of 2
raised by:   <the artifact that found it, as its file name in the run dir> § <section or finding id>
scope fence: <the files this order may open and change>

<the body — see the two cases below>
```

- **Who writes it.** `tech-lead` in INTEGRATION mode writes its own: it cannot
  dispatch, so it names the paths in `handoff` and the orchestrator relays each
  as a fresh work order. Every other gate — `quant-audit`, `ux-review`,
  `reviewer`, `protocol-lint` — returns a verdict and cannot write orders either, so the
  orchestrator writes the request that carries their finding. One mechanism,
  with the finding one file further away.
- **If you found it, state it.** In the body: the finding (file:line, specific),
  why it matters (the consequence, not the rule), and what would satisfy it. You
  are the source, so this is original text. "Violates convention" gets argued
  with; "the frontend types this as required and the backend returns null when
  history is short, so the card throws on a new import" gets fixed.
- **If you are relaying it, point at it.** `raised by:` names the block, and
  that block *is* the specification. Do not restate it — a paraphrased change
  request is the relayer's judgment wearing the gate's authority. The finding's
  own report already carries the where, the claim, the actual, the impact and
  the expected, in the words of the lane that owns the subject.
- **`scope fence` is what makes the order safe to relay.** It names the files
  this dispatch may open and change, and nothing else. An engineer handed a
  finding it did not produce has no boundary but its own judgment without it.
- **`raised by` names a path inside the run**, never a quotation of it. A change
  request whose source cannot be opened is a claim rather than a relay, and
  `check_report.py` fails it.
- **Write that path as the file name in the run dir** (`09-integration.md § risks`)
  or as an absolute path. A path relative to the repo root
  (`agentic/runs/<run-id>/09-integration.md`) is not found.
- **Only `BLOCKING` holds the slice.** `SHOULD_FIX` is recorded in the ledger's
  `Open` table and reaches the human at close-out — through that table or not at
  all, and the check reads it.
- **`severity` is derived from the verdict, not from the gate's own word.** Each
  gate grades findings in its own vocabulary — `CRITICAL | MATERIAL | MINOR` for
  the quantitative researcher, and others elsewhere — and those words say how
  bad, not whether the run stops. The finding that a `FAIL` rests on is
  `BLOCKING`; one the same report raised without failing on it is `SHOULD_FIX`.
  A gate's grade copied straight across is a severity nobody decided.
- **The lane receiving one fixes exactly what it names.** Adjacent improvements
  are a new order, not a bonus. Disagreement goes in `risks`, and the work still
  gets done; a second disagreement on the same finding goes to the human.

---

## 6. The three result fields are not the same thing

| Field | Question | Who fills it |
|---|---|---|
| `status` | Did this **order** run to completion? | every lane |
| `verdict` | What is the **judgment** this lane was asked for? | gate lanes only — everyone else writes `NONE` |
| `verification.result` | What did the **command** print? | every lane that ran one |

A gate that completed its review and found problems is `status: DONE` +
`verdict: FAIL` (reviewer) or `verdict: CHANGES_REQUESTED` (tech lead
INTEGRATION). It is **not** `status: PARTIAL` — the order succeeded; the thing
it judged did not.

Only `tech-lead` in `INTEGRATION` mode may emit `CHANGES_REQUESTED`. Only
`reviewer`, `tech-lead`, `quantitative-researcher` in `AUDIT` mode, `designer`
in `UX-REVIEW` mode and `protocol-linter` may emit `PASS` or `FAIL`. Every other lane writes
`verdict: NONE`.

## 7. Field discipline

- `status: PARTIAL` is honourable. Claiming `DONE` on unverified work is the
  single most expensive failure in this network.
- **`status: DONE` requires `verification.result: PASS`**, unless the order's
  `verification` field was `NONE`.
- `REFUSED` when the order contradicts a project guardrail — say which one.
- `contract_notes` is how cross-lane drift gets caught. A backend agent that
  changes a schema **must** emit a contract note naming the client type and the
  contract doc that now lag.
- `skill_calls` is where a capability pack's skill pointer proves it fired —
  not `risks`.
- If your pack names a condition for calling the Skill tool and this order met
  it, record it here before you finalize the choice the condition gates.
- A tradeoff named elsewhere in your own report with `skill_calls` denying it
  is a contradiction in your own artifact, and the next gate treats it as one.
- Empty sections stay in with a **bare** `- none`. Silence is ambiguous, and
  `- none — because X` is counted as one real entry, so your head advertises
  work that does not exist. If the reason matters, it is a `risks` bullet.

## 8. The report is checked, not trusted

```bash
python <agenticRoot>/scripts/check_report.py <report_to path> --lane <lane>
```

Run this on your own artifact before returning — **if your `tools:` includes
`Bash`.** Exit 0 means it is routable; non-zero prints exactly what is wrong.

**If you have no `Bash`, you cannot run it, and that is expected.** `scout`,
`docs-engineer` are deliberately shell-less; § 4 says what
happens to your artifact and your head instead. Put your effort into the
artifact rather than auditing it by hand, and say nothing about any of it in
`risks`: a bullet spent apologising for a tool you were never granted is a
bullet the next lane has to read for nothing.

It checks that the enums are real values, that every section is present, that an
empty section says `- none`, that `DONE` is not paired with `NOT_RUN` on an
order that named a command, that a non-gate lane has not issued a verdict, that
bullets are within length, and that your head's counts match your artifact. It
does **not** check whether the content is true — no script can. It checks that
the report is routable.
