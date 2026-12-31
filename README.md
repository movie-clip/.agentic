# `.agentic`

An orchestrated agent network for the repos under `C:\projects\investments\`.
Design rationale in [`ARCHITECTURE.md`](./ARCHITECTURE.md); plans in
[`ROADMAP.md`](./ROADMAP.md); open problems in
[`TECH-DEBT.md`](./TECH-DEBT.md). Version history is `git log`.

```
.agentic/
├─ ARCHITECTURE.md                        ← the current design and why (human-facing)
├─ ROADMAP.md                             ← what comes next, ordered
├─ TECH-DEBT.md                           ← what is wrong or missing now + the enforcement map
├─ PROTOCOL.md                            ← THE contract, core. Everyone reads this.
├─ protocol/                              ← role-scoped extensions. Read exactly one.
│  ├─ orchestrator.md      ledger · phases · control loop · relay rule
│  ├─ gates.md             verdicts · gate independence · change requests
│  ├─ packs.md             applying pack_corrections at close-out
│  └─ authoring.md         rules for writing agents, packs and protocol
├─ scripts/check_report.py                ← validates an artifact, its head, and the run ledger
├─ scripts/ledger.py                      ← applies one head's worth of ledger updates in a call
├─ scripts/check_network_edit.py          ← a network-layer edit with no passing protocol-lint
├─ scripts/replay_corpus.py              ← replays check_report.py over corpus/, the local copy of real closed runs
├─ scripts/run_stats.py                  ← per-run and per-lane numbers read off ledgers: intake budget, spent, rulings, gate FAILs
├─ scripts/usage.py                      ← tokens and duration per dispatch, from the lane's transcript; the orchestrator's per run, from the session's
├─ scripts/pine_check.py                  ← tradingview's Pine linter
├─ scripts/test_*.py                      ← one test file per script above
├─ scripts/hooks/report_artifact_gate.py  ← PostToolUse: checks an artifact as it is written
├─ scripts/hooks/report_head_gate.py      ← the handback: no lane delivers a bad head; the stop: usage is recorded
├─ scripts/hooks/network_edit_gate.py     ← Stop: says so when a network edit has no lint
├─ scripts/hooks/pre-commit               ← copy into .git/hooks: an unlinted network edit cannot be committed
├─ scripts/hooks/test_hooks.py            ← pins all three hooks' exit codes and bounds
├─ corpus/                                ← real closed runs for replay_corpus.py — local only, gitignored
├─ .claude/settings.json                  ← this repo's own session: plugins + the Stop hook
├─ .claude-plugin/marketplace.json        ← makes this dir a local marketplace
├─ plugins/agentic-core/                  ← project-AGNOSTIC layer
│  ├─ .claude-plugin/plugin.json
│  ├─ hooks/hooks.json                    ← wires the two report hooks in every bound repo
│  ├─ hooks/run.py                        ← finds the network root from .agentic.json; silent elsewhere
│  ├─ evals/<case>/case.yaml              ← `claude plugin eval` cases: intake, grill, story and build, from real runs
│  ├─ skills/
│  │  ├─ orchestrate-feature/SKILL.md     ← the entry point; runs in the main session
│  │  ├─ grill-plan/SKILL.md              ← human stops: questions to the lane, facts checked, then you
│  │  └─ agentic-protocol/SKILL.md        ← a stub that points at PROTOCOL.md
│  └─ agents/
│     ├─ producer.md                sonnet/high    roadmap · epics · sequencing; drafts the story (STORY mode)
│     ├─ quantitative-researcher.md opus/medium    formulas · trust classes · financial gate
│     ├─ scout.md                   sonnet/medium  read-only recon
│     ├─ tech-lead.md               opus/medium    design pass + integration gate
│     ├─ engineer.md                opus/low       backend and frontend lanes
│     ├─ test-engineer.md           sonnet/high
│     ├─ docs-engineer.md           sonnet/medium
│     ├─ designer.md                sonnet/high    UX spec + design gate (screenshots)
│     ├─ reviewer.md                opus/medium    acceptance gate
│     └─ protocol-linter.md         opus/medium    authoring gate — network files vs authoring.md
├─ .agentic.json                          ← { agenticRoot: "." } — lets the linter bind here; no project
└─ runs/<date>-<slug>/                    ← lint runs over edits to the network's own files

<repo>/                                   ← each bound project, e.g. portfolio
├─ .agentic.json                          ← { agenticRoot, project, projectDir: "agentic" }
└─ agentic/                               ← project-SPECIFIC layer, committed with the code
   ├─ project.md                          ← the binding profile
   ├─ phases.md                           ← phase → lane binding (orchestrator only)
   ├─ runs/<date>-<slug>/                 ← run ledgers — local only, gitignored
   └─ capabilities/                       ← one pack per lane: product.md, backend.md, …
```

## Install

**1. Bind the repo.** Create `.agentic.json` at the repo root:

```json
{ "agenticRoot": "../.agentic", "project": "portfolio", "projectDir": "agentic" }
```

This one file is the entire binding. Commit it — it is how any agent, in any
session, finds the network and the project's own `agentic/` folder.

**2. Register the marketplace and install the plugin.** From Claude Code with
`C:\projects\investments\portfolio` open:

```
/plugin marketplace add C:\projects\investments\.agentic
/plugin install agentic-core@agentic
```

**3. Verify — and this step is not optional.** Run `/plugin`; `agentic-core`
should show as installed. (`/agents` no longer lists them; ask Claude "which
subagents do you have?" instead.)

Then check **which copy is actually installed**:

```bash
cat ~/.claude/plugins/installed_plugins.json
```

Read three fields: `version`, `installPath`, and the marketplace `source` in
`known_marketplaces.json`.

### The version trap

`/plugin marketplace add <local path>` and `/plugin marketplace add <git url>`
produce marketplaces that look identical in `/plugin` and behave completely
differently:

| Source | Where the code comes from | Effect of editing this directory |
|---|---|---|
| **local path** | this working directory | live after `/reload-plugins` |
| **git url** | a clone under `~/.claude/plugins/marketplaces/` | **none.** Edits do nothing until committed *and pushed*, then re-installed. |

If a git-sourced marketplace is registered, `/reload-plugins` reloads the clone,
not your work. This bit us on the first real run: `v0.2.3` from a stale GitHub
clone answered a request while `v0.3.0` sat uncommitted on disk, and nothing in
the output revealed the mismatch — it just produced a plausible answer to a
question the current architecture would have handled differently.

**Which is why the orchestrator now announces its version as its first line of
output.** If you do not see

```
agentic-core v<version> · project <name> · phases <...> · budget <n>
```

then either the skill did not load or you are on a pre-0.3 copy. Either way,
stop and check before trusting anything that follows.

**While iterating on the network**, use the local path source. Edits to a
`SKILL.md` take effect immediately; changes under `agents/` or
`.mcp.json` need `/reload-plugins` or a restart.

### Fallback wiring

If the marketplace route gives you trouble on Windows, a directory junction
works and needs no plugin machinery at all:

```
mklink /J C:\projects\investments\portfolio\.claude\agents C:\projects\investments\.agentic\plugins\agentic-core\agents
```

Same for `skills`. You lose namespacing and versioning; you keep everything
else. Fine for evaluating whether the design earns its keep.

## Use

```
/agentic-core:orchestrate-feature add a per-sector drawdown breakdown to the Risk tab
```

Or just describe what you want — `orchestrate-feature`'s description is written
to trigger on ordinary phrasing.

What happens. A run is a set of phases, and a phase runs only when its trigger
is true of the request (`ARCHITECTURE.md` § 2), so a small request takes a few
of these steps and a new feature takes most of them:

1. The orchestrator binds to the project via `.agentic.json`, gives every
   phase of the project's `phases.md` a verdict, and derives the budget.
2. **Scout** checks a claim about the repo the run would otherwise build on.
3. **Producer** reads the roadmap and returns a delivery brief: already shipped,
   fits an active story, new story, new epic, or decline. You approve it.
4. **Quantitative researcher (research)**, if the substance is mathematical,
   establishes the formulas, trust classes and metrics inventory *before* the
   story is written — so the acceptance criteria are groundable.
5. If a story is needed, the **producer** drafts it in STORY mode and you
   approve it. This is a deliberate human gate — acceptance criteria are the
   contract everything downstream is measured against.
6. **Designer (UX)** settles the flow, screens, states and copy of a change a
   person will see.
7. **Tech lead (design)** settles the contract, the reuse, and the lane split
   before any engineer starts. You approve the lane plan.
8. **Engineers** run one order at a time, each in its own context, and write
   the tests of what they build. Contract notes route forward between lanes.
   The **test engineer** takes tests-only work.
9. **Quantitative researcher (audit)** independently recomputes any changed
   number.
10. **Tech lead (integration)** gates the engineering; change requests are
    relayed by path to the owning lane.
11. **Designer (UX review)** compares the running app with the UX spec.
12. **Reviewer** gates acceptance against the story.
13. **Docs engineer** reconciles the docs and applies pack corrections.
14. You run the suite and commit. Where a project's `phases.md` declares a
    `## Tracker`, the orchestrator commits to the run's branch and opens the
    pull request instead, through the tracker's MCP server. No agent merges.
    Where the block also names a `check`, the orchestrator reads that check
    on the pull request as lanes return and never waits for it, so a pull
    request can still be red after the run closes.

At each human stop the `grill-plan` skill sends fact questions back to the
lanes and puts only the remaining decisions to you.

### Two runs at once

One session per checkout. A run that builds needs the working tree to itself
(`protocol/orchestrator.md` § 1), so a second run gets a second checkout of
the same repo:

1. Make a sibling git worktree beside the main checkout, at the same folder
   depth, so the relative `agenticRoot` in `.agentic.json` still resolves:
   `git worktree add --detach ../<repo>-wt2 origin/main`.
2. Set it up as the project's docs say: dependencies, `.env`, and whatever two
   checkouts must not share (ports, database, container names).
3. Before each run there, `git fetch origin` and
   `git switch --detach origin/main`, so the run reads the current packs.
4. Start one session in each folder, with requests in different areas of the
   code.
5. Merge one pull request at a time. A run takes the default branch before
   its close lane only if that branch moved while the run was open
   (`orchestrator.md` § 8). When both runs close first, the second pull
   request falls behind after the first merge: update its branch on the host
   and merge when its gate is green. If the update conflicts or the gate goes
   red, start a run on that branch with the failure as the request.

Each checkout keeps its own `agentic/runs/`. Stats over both:
`python scripts/run_stats.py <checkout>/agentic <second checkout>/agentic`.
`claude --worktree` and agent view are not supported (TD-29).

## What is deliberately not automated

**Story approval.** The producer drafts the story; a vertical slice with no
approved story stops the orchestrator. That gate exists to catch bad
acceptance criteria before code, and automating past it would remove the only
cheap place to catch them.

**Merging.** No lane commits and no agent merges. In a project with a
`## Tracker` block the orchestrator commits to the run's branch and opens the
pull request; you merge it. Elsewhere you commit. The repo's own commit hook
and CI are the real authority.

**The final test run.** The reviewer agent is a cheap pre-check for things a
green suite cannot see — a missing acceptance criterion, a lagging contract doc.
It is not a substitute for the project's own test command or its CI.

## Current state

v0.10.40 on 2026-12-31 — `plugins/agentic-core/.claude-plugin/plugin.json` is
the authority. Ten agents fill fifteen lanes. Seven bound projects, each with
its own profile, packs and runs in its repo's `agentic/` folder: `portfolio`,
`budget`, `tradingview`, `datoro`, `los-tres`, `los-tres-collector`, and
`impact` (at `C:\projects\impact`, outside this folder). Three have run:
`los-tres`, `los-tres-collector` and `impact`.

- **What is wrong or missing:** [`TECH-DEBT.md`](./TECH-DEBT.md), including the
  enforcement map — which rules a script backs and which rest on trust.
- **What comes next:** [`ROADMAP.md`](./ROADMAP.md).
- **How it got here:** `git log`.

## Extending

Adding a project: follow `protocol/authoring.md` § "Adding a project" — an
`agentic/` folder with profile, phases and packs in that repo, plus
`.agentic.json`. The `plugins/` layer is untouched — that is the whole reason
for the split.

Adding an agent: agent files carry **zero** repo specifics. If you are writing
`pytest` into an agent file, that line belongs in a capability pack. See
`protocol/authoring.md`.

Keeping a pack indexed: every pack opens with `## Index` naming its always-read
sections and a "read it when" row for the rest, and every section must appear
there exactly once. A section is conditional **only** if an agent can evaluate
the condition before reading it — see `protocol/authoring.md`. Never rewrite an
index with a pattern that also matches the pack's own tables; that mistake
duplicated content into four packs during v0.4.

Keeping a pack honest: when a run surfaces something the pack failed to warn
about, the agent reports it in `risks`. Those entries are the pack's maintenance
backlog — fold them in, or the pack decays into a document that describes the
repo as it was.
