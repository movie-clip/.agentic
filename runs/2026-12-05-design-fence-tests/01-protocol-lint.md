REPORT 2026-12-05-design-fence-tests/01
status:      DONE
verdict:     PASS
changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; git diff; read tech-lead.md, engineer.md, PROTOCOL.md, orchestrator.md § 6 against authoring.md
  result:    PASS
  detail:    plugin validate: Validation passed, 0 parse errors; anchor: protocol/authoring.md (rules 1-9), cross-read against engineer.md Scope discipline and Tests sections and orchestrator.md section 6; 0 BLOCKING, 1 SHOULD_FIX; 0 UNVERIFIED premises

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - SHOULD_FIX (rule 8, authoring.md § Writing for the reader you actually have) tech-lead.md:67-72 — item 3 now carries five facts in one paragraph; would satisfy: move lines 70-72 into a sub-bullet under item 3 so the broken-test fact routes on its own.

skill_calls:
  - none

risks:
  - Rule 9 checked, no conflict: tech-lead.md:70 puts broken-by-design tests in the changing lane's boundary, which matches engineer.md:105-112 (settle in-scope breaks, report out-of-scope ones) and orchestrator.md:833-834 (tied tests go in that lane's scope).
  - Rule 9 checked, no conflict: tech-lead.md:68-69 (test lane gets only work no source change belongs with) agrees with lines 70-72, since a test broken by a lane's change belongs with that change.
  - Rule 7 for the new "Search the tests" step: tech-lead.md:4 reads `tools: Read, Write, Glob, Grep, Bash, Skill, mcp__project__run_tests, mcp__project__check_gates`; Glob and Grep cover it.
  - Rules 3 and 4 unaffected: tech-lead.md:5-6 `model: opus`, `effort: medium` match the authoring.md tables; plugin.json:3 is a version bump only, 0.10.26 to 0.10.27.
  - Outside scope: plugin validate also reports LICENSE_MISSING and ICON_MISSING under the plugin-directory profile; neither is a parse error and the validation result is PASS.
