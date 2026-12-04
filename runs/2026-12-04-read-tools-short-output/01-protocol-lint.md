REPORT 2026-12-04-read-tools-short-output/01
status:      DONE
verdict:     PASS
changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <report_to> --lane protocol-lint
  result:    PASS
  detail:    validate passed, 0 parse errors; linted plugins/agentic-core/agents/engineer.md and plugins/agentic-core/agents/test-engineer.md against protocol/authoring.md (external anchor); 0 BLOCKING, 1 SHOULD_FIX; 2 UNVERIFIED premises

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - SHOULD_FIX (authoring.md § "Writing for the reader you actually have", one fact per unit): plugins/agentic-core/agents/test-engineer.md:56-60 folds the batching rule into the read-tools paragraph under a bold lead naming only the first. Satisfy: give "Send the reads you need in one response." its own bold-led paragraph, as engineer.md:40 does.
  - Layer (rule 1): PASS. authoring.md § "The four-layer split" lists "tool discipline" in the Role row; the new text names only generic tools (`Read`, `Grep`, `cat`, `sed`, `head`, `grep`) and no repo path, framework or command.
  - One rule, one home (rule 2): PASS. The rule binds Role files only; the same lane rule in two agent files is the Role layer's normal shape (each file is self-contained, as Bind first is). Grep of PROTOCOL.md, protocol/*.md and skills found no existing copy.
  - Tool premises (rule 7): PASS. Both files declare "tools: Read, Write, Edit, Glob, Grep, Bash, Skill, mcp__project__run_tests, ..." (engineer.md:4, test-engineer.md:4), so `Read`, `Grep` and a `Bash` redirect to a log file are all runnable.
  - Q1 answer: yes, agrees. PROTOCOL.md § 3 "When the order and your capability pack disagree" governs order vs pack; the new sentence governs agent file vs pack, a different pair. It names which wins and is scoped to "that case", as authoring.md § "Two instructions may not disagree" requires.
  - Q2 answer: no contradiction. test-engineer.md:78-80 runs the pack's narrow command while working, then the order's `verification` in full; "narrowest command that answers your question" (line 82) fits both, and the long-log clause shortens output without narrowing the command.
  - Rule 9, bind order: no contradiction. PROTOCOL.md § 1 and both Bind first blocks order reads by dependency (index before sections); "Send the reads you need in one response" covers reads already known, so a dependent read cannot be batched and is not asked to be.

skill_calls:
  - none

risks:
  - UNVERIFIED: bound projects' packs (capabilities/testing.md, backend.md, frontend.md) were not opened, so whether one names a shell read the new carve-out must cover, or prescribes a command it now overrides, is unconfirmed.
  - UNVERIFIED: the cost claim "ten single reads cost ten times what one batch of ten does" (engineer.md:41, test-engineer.md:59-60) is a fact about billing, not authoring, and was not measured here.
  - "Send a long log to a file" creates a file that PROTOCOL.md § 3 "Leave nothing behind" makes the lane remove before reporting; the two are compatible, not a contradiction, but neither text reminds the lane of the other.
  - Outside scope: `claude plugin validate` reports LICENSE_MISSING for the plugin directory profile (no LICENSE, no `license` in plugin.json); it does not fail validation and touches no scoped file.
