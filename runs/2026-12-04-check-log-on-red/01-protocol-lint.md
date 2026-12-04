REPORT 2026-12-04-check-log-on-red/01
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, 0 errors; linted protocol/orchestrator.md, protocol/authoring.md, plugins/agentic-core/skills/orchestrate-feature/SKILL.md against authoring.md rules 1-9; 0 BLOCKING, 1 SHOULD_FIX; anchor authoring.md (not under edit at a rule) plus orchestrator.md § 5-8; 1 UNVERIFIED premise

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - SHOULD_FIX rule 8 (authoring.md § Writing for the reader): protocol/orchestrator.md:956-963, the "Red is a finding" bullet is ~620 chars carrying five facts (call, save, naming, dispatch, why).
  - To satisfy rule 8: split orchestrator.md:956-963 into one bullet for calling the log tool and saving `<nn>-check-log.txt`, and one for dispatching with the job name and that file in `inputs`.
  - Three-case question: yes. Row names a log tool: orchestrator.md:956-963. Row names none, or the log states no failure: :964-965. The lane cannot reproduce: :966-968.
  - § 5 (relay by path): agrees. The log reaches the lane as a run-dir path in `inputs`, with verbatim lines, not a paraphrase (orchestrator.md:957-961).
  - § 7: agrees. orchestrator.md:871-873 adds `<nn>-check-log.txt` to what the main session writes, and § 8 (:958) is the only place that writes it.
  - § 8 hard limits: agree. A log read is neither re-run nor cancel (:993-994). The lane gets a file, not the server's tools (:901). The read costs no budget (:975-976).
  - Layer split (rule 1): the changed lines in the three files name no host and no host tool. `<tool>`/`<arguments>` are placeholders (authoring.md:498); "job" is generic CI vocabulary.
  - authoring.md:498-506 agrees with orchestrator.md § 8. The four lint checks (:508-512) contradict neither § 8 nor SKILL.md:236.
  - SKILL.md:236 agrees with § 8 and cites it. "with the failed job's log" summarises the saved excerpt; it does not restate the rule (rule 2).
  - Run-dir mechanics: check_report.py globs `*.md` only (scripts/check_report.py:1560), and report_artifact_gate.py skips non-.md (:49). A `<nn>-check-log.txt` trips no check.

skill_calls:
  - none

risks:
  - UNVERIFIED: authoring.md:504 assumes `.mcp.json` can limit a tracker server to one named tool. Seen only for the los-tres server (X-MCP-Tools header). Another host's server may have no such setting.
  - The requirement at authoring.md:504-505 (grant the log tool, and no re-run/cancel/start tool) is in neither the repo-side list (:467-481) nor the four lint checks (:508-512). So an onboarding lint will not check it.
  - § 8 does not name the case where the row names a log tool but the call errors or the tool is missing from the session. The nearest reading is the "No log tool" bullet (orchestrator.md:964), which leads to the same action.
  - Out of scope: `claude plugin validate` also printed plugin-directory notices (LICENSE_MISSING, ICON_MISSING) against plugin.json. These do not change the core validation result.
