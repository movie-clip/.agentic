# Decisions — 2026-12-03-hook-checked-head

## D-1 · verify · 2026-12-03
open decision:  a lint run budgets one dispatch, so one re-lint reaches twice the original budget. May each of the two lint runs of this plan (one ledger call per head, no second head check) use up to 3 lint dispatches?
raised by:      the plan put to the human in session: "Steps 1 and 2 each cost a lint run (up to 3 dispatches, under your earlier ruling) and one eval run of about $0.50. Go on steps 1 and 2?"
ruling:         "proceed"
by:             the human, in session
