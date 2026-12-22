REPORT 2026-12-22-doubt-defaults-as-tests/01
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate plugins/agentic-core
  result:    PASS
  detail:    exit 0, frontmatter parses. 1 BLOCKING, in plugins/agentic-core/skills/grill-plan/SKILL.md; plugins/agentic-core/skills/orchestrate-feature/SKILL.md clean. Anchor: authoring.md, plus orchestrator.md section 2. 0 UNVERIFIED premises.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - F1 BLOCKING, authoring.md § Two instructions may not disagree: grill-plan/SKILL.md:48-49 replaces the tie-break for a node that fits the human-decision row and another row, but guards only the assumed list. Such a node can now go nowhere or only to a lane. State which row wins; see § F1

skill_calls:
  - none

risks:
  - The removed framing default had no time limit, while step 5's test sits at intake. Whether doubt in the mid-run re-check (orchestrate-feature/SKILL.md:151) needs its own default is not something the text settles.

## Orchestrator brief

- Verdict FAIL on one finding, F1, in grill-plan § 2. Both orchestrate-feature hunks pass.
- § F1: the finding, its consequence, and what would satisfy it.
- § Answers to the order: one verdict per definition_of_done question.

## F1

**Rule.** authoring.md § "Two instructions may not disagree": reword one, or
state which wins; "silence is not" a resolution.

**Where.** `plugins/agentic-core/skills/grill-plan/SKILL.md:48-49`, against
the table rows at lines 34, 37 and 38.

**What is wrong.** The table's rows overlap. The old sentence covered every
overlap with the human-decision row ("a human decision or anything else"). The
new one limits entry to the assumed list, and sends a node to the human only
when it "fits no other row". Two overlaps are left with no winner:

| Node | Rows it fits | Can now go |
|---|---|---|
| The brief places a card in a tab and cites the path of that tab's file | settled (34: "cites a path"), human decision (38: "placement") | nowhere; the human never sees it |
| The plan adds a dependency and gives no source | lane gap (37), human decision (38: "new dependency") | the lane; if the revision cites a path, the node reads as settled and drops out (§ 3, line 60) |

**Why it matters.** The orchestrator picks a row and nothing records that a
human-decision class also applied, so a placement, scope or dependency choice
can pass the stop unasked.

**What would satisfy it.** Keep the new test for the assumed list, and add
which row wins when a node also fits the human-decision row. For example:

> A node in a human-decision class goes to the human even when the artifact
> cites a path for it; only a `decisions.md` entry or a repo doc settles it. A
> fact or lane gap under it is dispatched first (§ 3), and the node then goes
> to the human.

Any wording works if it decides both table cases above. Keep the repo-doc row
(35) as an exception: its nodes are ones the lane offered as open, so they also
match "anything the lane escalated" in row 38.

## Answers to the order

| Question | Answer |
|---|---|
| Step 5: can a phase the old sentence fired be recorded `not triggered` without a fact? | No. With no fact that makes the clause false, the row is `pending`. |
| Step 5 against orchestrator.md § 2 | Agrees. § 2 wants the grounds recorded, and its example, "defect in shipped behaviour", is such a fact. The `ground-truth` limit follows directly and still narrows that row. |
| Framing: was a default lost at intake? | No. Step 5 covers every row, framing included. The mid-run case is in `risks`. |
| grill-plan: can a node now reach the assumed list? | No. An assumed default must pass "no human-decision class applies"; a node that fails a test there and fits no other row goes to the human. |
| grill-plan: can a node now reach a lane, or nowhere? | Yes to both: F1. |
| New sentence against the table above it | It agrees with the two assumed-list rows, and leaves the overlaps in F1 undecided. |
| Restates orchestrator.md? | No. § 2 says to record the false clause; it does not say what a row with no such fact becomes. The grill-plan sentence applies that skill's own table. |
| Does either skill disagree with itself or the other? | grill-plan with itself, F1. No disagreement between the two skills, or within orchestrate-feature. |
| Other authoring.md rules | No finding. The hunks touch no frontmatter, model, effort, index or tool command, and add no project-specific text. |
