# Decisions — 2026-12-03-host-check-read

## D-1 · verify · 2026-12-03
open decision:  a lint run budgets one dispatch, so one re-lint reaches twice the original budget. May the lint run of the host-check read (v0.10.19) use up to 3 lint dispatches?
raised by:      the prepared plan put to the human in session, § A5 "Ship checks": "lint run, scope: orchestrator.md, authoring.md, SKILL.md (up to 3 dispatches)".
ruling:         "yes it is, if everythign is clarified save into same file", then "both networks has finished their runs"
by:             the human, in session

## Note · where this run was linted
A `los-tres-collector` run (`2026-12-03-bug-fixes`) was open, stopped for the
human, when this edit was made. No live network file is edited while a run is
open, so the edit and this lint run were made on branch `v0.10.19-host-check`
in a second checkout of this repo. `agentic_root:` in the ledger is that
checkout. The branch lands on `main` by fast-forward, unchanged.
