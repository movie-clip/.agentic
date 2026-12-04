# Decisions — 2026-12-04-tests-with-the-build-lane

## D-1 · verify · 2026-12-04
open decision:  a lint run budgets one dispatch, so one re-lint reaches twice the original budget. May the lint runs for the admission rule (v0.10.21) and for this edit (v0.10.22) each use up to four linter dispatches?
raised by:      the orchestrator at the hard stop of run 2026-12-04-test-targets (`orchestrator.md` § 3), put to the human in session for both runs.
ruling:         "yes"
by:             the human, in session

## Note · the fourth dispatch is a third round on F1
`gates.md` § 4 sends a third round on the same finding to the human. Slot 03
left F1 open on one clause (`engineer.md`, the design-plan bullet did not
exclude a change request). The human had ruled in D-1, before slot 01, that
this run may use up to four linter dispatches, knowing they would be re-lints.
The orchestrator reads that ruling as covering slot 04 and says so to the
human in the session report. If slot 04 fails, the run stops for the human.
