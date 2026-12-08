REPORT 2026-12-08-inputs-named-sections/01
status:      DONE
verdict:     FAIL
changed:
  - runs/2026-12-08-inputs-named-sections/01-protocol-lint.md — this lint report

verification:
  command:   claude plugin validate ./plugins/agentic-core; then check_report.py on this artifact --lane protocol-lint
  result:    PASS
  detail:    plugin validate: Validation passed (no frontmatter errors). Anchor: authoring.md rules 1,2,7,8,9 against PROTOCOL.md, protocol/*.md, all 10 agents/*.md tools: lines, 3 SKILL.md. 1 BLOCKING (rule 9), 1 SHOULD_FIX (rule 8). 2 UNVERIFIED premises.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING, authoring.md § "Two instructions may not disagree": PROTOCOL.md:106-109 vs producer.md:272-274; see § Finding 1.
  - SHOULD_FIX, authoring.md § "Writing for the reader you actually have": PROTOCOL.md:106-109 is one bullet of ~255 characters carrying four facts, over the 200-character instruction-file limit; see § Finding 2.
  - PASS on layer placement: every lane that receives an order reads it, so core § 2 is its home (authoring.md § "One rule, one home"); orchestrator.md:769-771 and :840-841 cover the writer's side only, so no duplicate.
  - PASS on tool premise: all 10 agents hold Grep — e.g. scout.md:4 `tools: Read, Write, Glob, Grep`, docs-engineer.md:4 `tools: Read, Write, Edit, Glob, Grep`.

skill_calls:
  - none

risks:
  - UNVERIFIED: that design-plan names relayed with § (orchestrator.md:761 `§ contract`) are markdown headings; tech-lead.md:97-105 defines them as keys of a TECHNICAL PLAN block, so they may hit the whole-file fallback.
  - UNVERIFIED: how a lane matches a § name to a heading such as `## 2. Shape 1 — the work order` for `§ 2`; the bullet does not say whether a partial or numeric match counts.
  - reviewer.md:32 says read the story file end to end; that path arrives in `story:`, not `inputs`, so it is not a conflict today, but would become one if an order also listed the story with §.
  - The order's scope names no file by repo-relative path; authoring.md:403-405 says check_network_edit.py matches by path, so PROTOCOL.md and plugin.json may read as unlinted.
  - Bind reads (PROTOCOL.md:7,43 and every agent's bind list) say read PROTOCOL.md and the extension in full; they run before inputs, so an order naming them with § finds them already read. Not filed.

## Orchestrator brief
- Verdict FAIL on one BLOCKING rule-9 finding; the fix is one clause in the PROTOCOL.md:106-109 bullet, by the main session.
- Finding 1: the new § bullet versus producer.md:274 and protocol-linter.md:102, which say read the input or subject whole.
- Finding 2: SHOULD_FIX, bullet length; route to an Open row.

## Finding 1

Rule: authoring.md § "Two instructions may not disagree" (lines 249-263) — rule 9, BLOCKING.

Where:
- PROTOCOL.md:106-109 (new): "An `inputs` line that names sections with `§` asks for those sections. ... read the named sections and not the whole file. Read further when your work needs it."
- plugins/agentic-core/agents/producer.md:272-274: "You will be given the approved delivery brief, and where the work is mathematical, the quantitative researcher's research brief. Read both completely."
- Same class, second site: plugins/agentic-core/agents/protocol-linter.md:102: "Read the file end to end before judging any part of it." The subject file can arrive as an `inputs` line with § — this very order names `PROTOCOL.md § 2`.

Why it matters: a producer in STORY mode whose order names `02-delivery-brief.md § Scope` (orchestrator.md:840 tells the orchestrator to name inputs by section) is told by core to read that section and not the file, and by its agent file to read the brief completely. "Read further when your work needs it" conditions on need, not on another instruction, so neither text says which wins and the producer's report reads as compliant either way.

What would satisfy it — either one:
- Add to the PROTOCOL.md bullet a clause stating which wins, e.g. "Where your agent file tells you to read an input in full, that wins over the § suffix." This covers both sites and any future one.
- Or reword producer.md:274 and protocol-linter.md:102 to say they hold whatever section the `inputs` line names.

## Finding 2

Rule: authoring.md § "Writing for the reader you actually have" (lines 239-242) — rule 8, SHOULD_FIX, not a FAIL on its own.

PROTOCOL.md:106-109 carries four facts in one bullet (the rule, the Grep method, the read-further exception, the no-match fallback), about 255 characters. A rule and its exceptions are one fact (authoring.md:257-258), so the satisfying fix is to keep the rule and both exceptions together and move the Grep method out, or tighten the wording below 200 characters.
