REPORT 2026-12-04-engineer-red-rerun/01
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core; python scripts/check_report.py <this file> --lane protocol-lint
  result:    PASS
  detail:    plugin validate passed (0 frontmatter errors; LICENSE/icon are directory-listing checks only). Anchor: protocol/authoring.md, read in full. 1 BLOCKING (rule 9), 1 SHOULD_FIX (rule 8). 1 UNVERIFIED premise.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING F1, authoring.md § "Two instructions may not disagree": engineer.md:98-101 says chase a failure that comes and goes, but :117-118 gives a flaky test to the test lane and :110-111 says stop and report a broken test outside scope. see § Findings
  - F1 fix: make the bullet say which failures it covers, e.g. "Chase one that comes and goes only to learn whether your change causes it, with the narrowest command that still shows it; one it does not cause is reported, not fixed (see below)."
  - SHOULD_FIX F2, authoring.md § "Writing for the reader you actually have": engineer.md:98-101 is 255 characters and carries two facts (when to re-run; how to chase a flake). Split it, or fold the second into the F1 rewording.
  - F2 note: "with the narrowest command" partly restates engineer.md:42-43 ("Run the narrowest command that answers your question"); same file, so not a rule 2 finding. The new part is "not the full suite on each attempt".
  - No contradiction with engineer.md:96-97 ("Run the order's verification once, at the end"): a re-run after a change moves the end, and a flake chase runs a narrow command, not verification.
  - No contradiction with engineer.md:104-109 (a test your change breaks is yours): the chase is how a lane learns whether its change broke it; F1 is only the case where it did not.
  - No contradiction with PROTOCOL.md or protocol/gates.md: no rule there governs re-running a failed test; core § 7 and gates.md § 3 forbid claiming PASS on work not verified, which the bullet does not license.
  - No layer, model or effort finding: no repo path or framework in the new lines; model: opus and effort: medium match engineer's rows in authoring.md; plugin.json bump 0.10.25 -> 0.10.26 parses as JSON.

skill_calls:
  - none

risks:
  - UNVERIFIED: that a "red result" in a bound repo's runner can be narrowed to one test; the bullet assumes each project's testing pack names a single-test command, which I did not open.
  - Outside scope: engineer.md:34 bullet is 222 characters, over authoring.md's 200 for an instruction file; untouched by the diff, so not part of the verdict.

## Orchestrator brief
Verdict FAIL on one rule-9 finding (F1); one rule-8 SHOULD_FIX (F2) goes to Open.
- § Findings — F1 with the exact conflicting lines and the reading a lane would face; F2 with the length count.
One rewording of engineer.md:98-101 can satisfy both F1 and F2.

## Findings

### F1 — BLOCKING — authoring.md § "Two instructions may not disagree"

File: plugins/agentic-core/agents/engineer.md, lines 98-101 (new), against lines 110-111 and 117-118 (existing, same section).

Situation: the engineer's run shows a test that fails on one run and passes on the next.

- Line 98-101 directs: chase it, with the narrowest command that still shows it. No case limit.
- Line 117-118 directs: "a flaky test" is test-lane work. `test-engineer.md` line 3 confirms the test lane owns "fixing a flaky or failing test", and `orchestrator.md` line 835-836 routes a flaky test to a `test` order.
- Line 110-111 directs, for a broken test outside `scope`: do not touch it, stop and report.

A lane facing a flake its change did not cause, or one outside `scope`, has "chase" against "not yours / stop and report", and nothing says which wins. Authoring.md: "A rule and its exception are one fact. Splitting them into separate bullets is fine only when each bullet still says which cases it covers." The new bullet does not say.

Satisfied when lines 98-101 limit the chase to learning whether the lane's own change causes the failure, and say that a flake it does not cause is reported rather than fixed, pointing at the closing sentence (or line 110-111 for one outside scope). Example wording is in `handoff`.

### F2 — SHOULD_FIX — authoring.md § "Writing for the reader you actually have"

Lines 98-101 measure 255 characters (limit 200) and hold two facts: when a red result is re-run, and how a flake is chased. The "narrowest command" clause also repeats line 42-43. Split, or let the F1 rewording carry the second fact in its own bullet.
