REPORT 2026-12-22-doubt-defaults-as-tests/02
status:      DONE
verdict:     PASS

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    validation passed, frontmatter parses. 0 BLOCKING, 0 SHOULD_FIX in plugins/agentic-core/skills/grill-plan/SKILL.md and plugins/agentic-core/skills/orchestrate-feature/SKILL.md. F1 closed. Anchor: authoring.md. 0 UNVERIFIED premises.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - none

skill_calls:
  - none

risks:
  - none

## Orchestrator brief

- Verdict PASS. The paragraph at grill-plan/SKILL.md:51-55 closes F1 of slot 01.
- § F1 cases: how each case of F1's table is now decided.
- § Agreement: the paragraph against each table row, § 3, § 4 and the other skill.

## F1 cases

| Node | Decided by | Goes to |
|---|---|---|
| Placement whose artifact cites only the path of the file it lands in | "a path that only shows where the change lands does not" answer the decision | the human |
| New dependency given with no source | nothing cited answers it, so "otherwise it goes to the human, after any fact or lane-gap order" | the lane first (§ 3), then the human |
| The same dependency, after a revision that cites a path | the same test is applied when the tree is rebuilt and sorted again | settled only if the path answers the decision itself; otherwise the human |

Keeping a cited path or test result able to settle a human-class node leaves no
case of F1's table without a winner. The test is whether the source answers the
decision, and "only when ... otherwise" sends every other case to the human.

## Agreement

| Text | Result |
|---|---|
| Row 34, settled | Agrees. The row is broader, and the paragraph states the narrower test that wins for human-decision classes. |
| Row 35, settled by a repo doc | Agrees. A node the lane escalated leaves the human row when the doc answers it, and goes to the assumed list as the row says. |
| Row 36, a fact | Agrees. The fact order goes first and the node then goes to the human, unless what it found answers the decision. |
| Row 37, a lane gap | Agrees. The lane-gap order goes first; it no longer ends the node's path. |
| Row 38, a human decision | Agrees. The paragraph states the only ways out of this row. |
| Row 39, an assumed default | Agrees. The row already excludes human-decision classes, and the paragraph gives no route to it. |
| Lines 44-46, earlier `decisions.md` entries | Agrees. An entry that settled the node answers it. |
| Lines 48-49, the assumed-list sentence | Agrees. It covers nodes that fit no other row; the paragraph covers nodes that fit the human row and another. |
| § 3 | Agrees. Orders precede the human round that depends on them, "nodes the revision settled drop out" now reads through § 2's test, and gaps left open become human questions. |
| § 4 | Agrees. The questions take human decisions, and the assumed list takes only assumed defaults and repo-doc nodes. |
| orchestrate-feature | No disagreement. It hands the sorting to `grill-plan` and says nothing about how a node is sorted. |

The fix changes one answer of slot 01: a node can no longer reach only a lane,
or nowhere, while a human-decision class applies to it unanswered. The other
answers stand.
