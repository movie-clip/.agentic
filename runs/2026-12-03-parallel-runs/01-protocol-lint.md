REPORT 2026-12-03-parallel-runs/01
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; git diff -- protocol plugins/agentic-core/skills
  result:    PASS
  detail:    validate passed (0 errors; LICENSE/icon directory notes only). 4 BLOCKING (rule 9), 0 SHOULD_FIX in protocol/orchestrator.md and plugins/agentic-core/skills/orchestrate-feature/SKILL.md. Anchor: authoring.md. 2 premises UNVERIFIED.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING F1, rule 9: orchestrator.md:853,854 commit a merge carrying other runs' changes; hard limit at :876-878 says commit only what lanes in this run changed, whatever the request says. see § Findings
  - BLOCKING F2, rule 9: orchestrator.md:853 keeps every gate on a clean merge ("no line a lane wrote has changed"); gates.md § 4 and orchestrator.md:520-521 keep a verdict only while nothing touches what it read. see § Findings
  - BLOCKING F3, rule 9: orchestrator.md:855 re-runs only the integration gate after a code conflict is resolved; gates.md § 4 voids every gate whose read set the fix touched (review, quant-audit, ux-review). see § Findings
  - BLOCKING F4, rule 9: orchestrator.md:828-833 starts a second building run in its own checkout; :245 "leave it ... continue with the new request" and SKILL.md:83-84 say carry on in this one. see § Findings
  - Skill rows SKILL.md:221-223 cite § 8 for the branch checks, the commit check and the merge routing, and restate none of § 8's rules. No rule-2 finding.

skill_calls:
  - none

risks:
  - The one-checkout rule (orchestrator.md:828) sits in § 8, which :814-815 limits to tracked projects; its gate-command hazard also hits untracked runs. Whether it should cover them is design, not a lint finding.
  - SKILL.md Close report list (:251-262) does not name the "merged result was not tested" line § 8 (:859) requires; it cites § 8 on the last bullet, so this is an omission, not a contradiction.
  - UNVERIFIED: every tracked bound repo names its remote `origin` (orchestrator.md:843 says create from `origin/<default>`); no repo's remotes were opened.
  - UNVERIFIED: git refuses to check out a branch already held by another worktree (orchestrator.md:844 "a second checkout cannot hold it"); not run here.

## Orchestrator brief

Verdict FAIL on four rule-9 contradictions, all introduced by the new § 8 text in protocol/orchestrator.md. The SKILL.md rows cite § 8 correctly and add no finding of their own, but F4 needs SKILL.md Intake step 3 (or orchestrator.md § 1 "leave it") to say what happens when an unfinished run in this checkout has reached `build`. Parse check passed. No rule-8 findings.

- § Findings: F1 to F4, each with the rule, the file and line, and what would satisfy it.

## Findings

### F1 — rule 9 (Two instructions may not disagree): merge commit vs the commit hard limit

- Where: protocol/orchestrator.md:853 (clean: "commit and push it") and :854 (doc conflict: "then you commit"), against :876-878 ("You commit only what lanes in this run changed. Stage the paths their artifacts name; anything else `git status` shows goes to the human, not into the commit"), under "Hard limits, whatever the request says".
- Conflict: a merge commit carries every change the default branch gained since the cut. None of those were made by a lane in this run. The hard limit forbids the commit the table orders, and nothing says which one wins. The skill row at SKILL.md:222 ("commit the lane's paths") has the same problem when the merge is still in progress.
- What would satisfy it: put the exception in the hard-limit bullet itself, because a rule and its exception are one fact. For example: "You commit only what lanes in this run changed, except the merge commit § 8 orders before `close`, which also carries the default branch's changes."

### F2 — rule 9: a clean merge keeps every gate verdict, against gates.md § 4

- Where: protocol/orchestrator.md:853 "The run's gates stand: no line a lane wrote has changed".
- Conflict: gates.md § 4 (line 91-93) says verdicts stand "until something touches what they read", and orchestrator.md:520-521 keeps the other gates only because they "judged work nothing has touched". A clean merge can change other hunks of a file a gate read, or code that file calls. In that case the lines a lane wrote are unchanged, but what the gate read has been touched. The carve-out reaches further than the condition gates.md grants.
- What would satisfy it: either narrow the clean row to a merge that touches no path any gate in this run read (with another merge re-running those gates), or state outright that § 8 overrides gates.md § 4 for the merge, and why. Then cite that override from gates.md § 4 or orchestrator.md § 3, so a gate and the orchestrator read the same rule.

### F3 — rule 9: after a code conflict only integration re-runs

- Where: protocol/orchestrator.md:855 "re-plan: a work order to the build lane that wrote them, then the integration gate runs again".
- Conflict: resolving a code conflict is a build-lane edit to code that `reviewer`, `quant-audit` and `ux-review` may have judged. gates.md § 4 voids those verdicts, while :855 re-runs only integration. The row also names one gate, but which gates exist comes from the profile's `verify` rows. A project with no integration gate is left with nothing to re-run.
- What would satisfy it: "then every gate in `gates:` whose read set the resolution touched runs again (gates.md § 4)". Or name the gates by rule rather than by one lane.

### F4 — rule 9: a second building run in one checkout vs the intake "leave it" path

- Where: protocol/orchestrator.md:828-833 ("a run that builds beside another one is started in a checkout of its own"), against protocol/orchestrator.md:245 ("leave it: say so, and continue with the new request") and plugins/agentic-core/skills/orchestrate-feature/SKILL.md:83-84 ("Do not hold the new request on the human's answer about any other run unless the two runs touch the same files").
- Conflict: at intake the orchestrator finds an unfinished run in this checkout that has reached `build`, and the new request will build. § 1 and the skill say continue here unless the files overlap. § 8 says this run must start in a different checkout. Both are read by the same lane, in the same situation, and direct different actions.
- What would satisfy it: make the case explicit in one place and cite it from the other. For example, add to orchestrator.md § 1's "leave it" bullet, or to SKILL.md Intake step 3: "if a left run has reached `build` here and this request may build, tell the human it must start in its own checkout (§ 8)". The skill step should cite that rule, not restate it.
