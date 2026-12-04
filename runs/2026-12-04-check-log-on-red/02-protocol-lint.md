REPORT 2026-12-04-check-log-on-red/02
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, 0 errors; linted protocol/orchestrator.md, protocol/authoring.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md against authoring.md rules 1-9; 0 BLOCKING, 1 SHOULD_FIX; 01's SHOULD_FIX closed; anchor authoring.md (not under edit at a rule) plus orchestrator.md § 5, § 7, § 8; 1 UNVERIFIED premise

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - 01's SHOULD_FIX is closed: orchestrator.md:956-963 is now two bullets, read and save the log (:956-959) and dispatch the lane (:960-963), as 01 asked.
  - SHOULD_FIX rule 8 (authoring.md § Writing for the reader, "under 200 characters"): orchestrator.md:956-959 is 295 chars (read, save, `<nn>` naming, why); :960-963 is 233.
  - To satisfy rule 8: give the `<nn>` naming clause of orchestrator.md:957-958 its own bullet, or shorten :956-959 and :960-963 under 200 chars each; keep the why sentence.
  - Four-case question: yes. Log tool named: orchestrator.md:956-963. None named, call fails, log states no failure: :964-965. The dispatch at :960-963 applies in all four.
  - Rule 9 on the split: :961-962 "the saved file" refers back to :956's conditional save, and :964 names every case with no file. Each bullet says which cases it covers.
  - § 5 agrees: the log reaches the lane as a run-dir path in `inputs` (orchestrator.md:962), holding verbatim lines (:957), not a paraphrase.
  - § 7 agrees: orchestrator.md:871-873 lists `<nn>-check-log.txt` among what the main session writes; :957-958 is its only writer.
  - § 8 hard limits agree: a log read re-runs, cancels and starts nothing (:993-994); the read costs no budget (:975-976).
  - authoring.md:504-505 (fix b) agrees with § 8: where the server cannot limit its tools, § 8's limits still hold "where both have a gap" (orchestrator.md:1003-1004).
  - authoring.md:504-505 agrees with the repo-side list (:467-481): item 2 denies the merge tool and CLI; the new sentence adds a grant limit, and neither directs the opposite.
  - SKILL.md:236 is unchanged since 01 and agrees with orchestrator.md:956-963: the lane gets the log where the row names a log tool, and the row cites § 8.
  - Rule 1: the changed lines name no host and no host tool. `gh`/GitHub (authoring.md:472) and `github` (:492) are unchanged lines.

skill_calls:
  - none

risks:
  - UNVERIFIED: authoring.md:502-505 assumes a tracker server offers a tool returning a failed job's log. No host server's tool list was opened by this lint.
  - 01's risk 2 still holds: the `.mcp.json` grant limit (authoring.md:504-505) is in neither the repo-side list (:467-481) nor the four lint checks (:508-512), so onboarding lint will not check it.
  - Out of scope: `claude plugin validate` printed plugin-directory notices (LICENSE_MISSING, ICON_MISSING) against plugin.json; they do not change the core validation result.
