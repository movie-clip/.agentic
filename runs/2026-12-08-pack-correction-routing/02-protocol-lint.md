REPORT 2026-12-08-pack-correction-routing/02
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate C:/projects/investments/.agentic/plugins/agentic-core
  result:    PASS
  detail:    validate: Validation passed. Re-lint: F1-F14, S1, S2 all fixed; 4 new BLOCKING (F15-F18, frontend pack, rule 6), 1 SHOULD_FIX, 1 UNVERIFIED. Anchor: authoring.md (subject is not authoring.md); pack vs los-tres HEAD cee1d46, sentence by sentence.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - Fixed: F1 (packs.md:39-41 is one bullet holding the rule and its exception), F2 (routing sentence gone), F3-F9, F12 (paragraphs whole in § Layout, :93-:107), F10 (:113), F11 (:115).
  - Fixed: F13 (:24 row ends "or your order adds a link to `/go`"), F14 (:23 row names `ProductGrid`), S1 (:171 reads "the S4.2 bullet in § Admin"), S2 (removed by the F1 merge).
  - Wording: a sentence-level compare against HEAD finds only the five rows, five headings and the :171 pointer new; no sentence lost, none in two sections. The four cuts land at sentence boundaries.
  - Network edit: protocol/packs.md and plugin.json (0.10.28 to 0.10.29) raise no finding beyond S3. Every BLOCKING finding below is in the los-tres frontend pack.
  - BLOCKING F15 rule 6 — frontend.md:129 "The listing card and the compact shop line go tiny at 17rem" is a ShopLine hazard in § Listing pages; the :22 row omits ShopLine, so an order on ShopLine.module.css never reads it. see § Findings
  - BLOCKING F16 rule 6 — frontend.md:129 "A clamped heading link that must be a tap target" is a technique for any clamped link; its trigger is nothing an order states (as F12). Cut the sentence into § Layout.
  - BLOCKING F17 rule 6 — frontend.md:133 "A second static chip in a module shares the rule by a selector list" is a reuse rule for any module (as F9). Cut the sentence into § Layout.
  - BLOCKING F18 rule 6 — frontend.md:133 "A chip with long text (oil `.tag`)" is a chip technique for any wrapping chip row, home and product chips included (as F5). Cut the sentence into § Layout.
  - SHOULD_FIX S3 rule 8 — packs.md:39-41 bullet is 228 characters (limit 200). Rule 9 keeps the exception in it; trimming, e.g. "; one that bites any order or fits no row goes in an always-read section", satisfies both.
  - Bullet style, pack: the new index cells run long (:22 about 300 characters) but each is one condition list; the paragraphs are pre-existing wording, not judged per non_goals.

skill_calls:
  - none

risks:
  - UNVERIFIED: that the name prefixes in rows :22-:26 cover every file each topic section governs; I confirmed F15 by grep (ShopLine.module.css holds 17rem), not the rest of the roster.
  - F15-F18 were present in the round-1 text and missed by report 01; they are independent findings at round 1, and the ledger budget of 2 is spent by this dispatch.
  - claude plugin validate also printed LICENSE_MISSING (directory-submission profile only); not a frontmatter parse error and not caused by this edit.

## Orchestrator brief
Verdict FAIL on the los-tres frontend pack only; the network edit (packs.md, plugin.json) is clean but for SHOULD_FIX S3.
- All round-1 findings F1-F14, S1, S2 are fixed; see the first two `handoff` bullets.
- F15-F18: four sentences still in conditional sections that rule 6 sends back; each names its first words.
- § Findings below: the rule text cited and what satisfies each.

## Findings

**F15 — rule 6 and rule 5 (findable), authoring.md § Indexing a pack or profile.**
frontend.md:129, last sentence of the `ListingCard` paragraph: "The listing card and
the compact shop line go tiny at 17rem, not 14rem: at 225 to 270 px a column beside
the image or the price broke names per character (S19.6 CR-2)." The compact shop line
is `ShopLine` (`ShopLine.module.css` carries the 17rem rule). The § Listing pages row
(:22) names no `ShopLine`; an order whose scope is `ShopLine.tsx` or its module fires
only § Shop lines (:24), which describes the compact size but not this breakpoint.
The same shape as F14. Satisfied by moving that sentence into § Shop lines and the go
link, whose row names both `ShopLine` and `ListingCard`, or by adding `ShopLine` to the
:22 row.

**F16-F18 — rule 6, authoring.md § Indexing a pack or profile.** "Sections that
describe hazards the reader cannot anticipate — gotchas, reuse inventories ... are
always-read", except "a hazard that bites only one kind of work", whose row names
that work by what the order states. Each sentence below is a technique or reuse rule
whose trigger is no path in `scope`; report 01 sent F5, F9 and F12 back to § Layout on
the same reading. Satisfied by cutting each sentence, at its sentence boundary, into
§ Layout.

| # | Line | First words | Why it bites beyond the topic |
|---|---|---|---|
| F16 | 129 | "A clamped heading link that must be a tap target" | any clamped heading link that must meet the tap target (a card title, a home department link) |
| F17 | 133 | "A second static chip in a module shares the rule" | a reuse rule for any module that adds a second chip |
| F18 | 133 | "A chip with long text (oil `.tag`)" | any chip in a wrapping flex row; chips also sit on the home (`HomeDepartments`) and product card (`ProductHero` tags) |

The rest of § Listing pages, § Product page, § Shop lines, § Home page and § Admin
was read again and stays: each paragraph names a component, page or form/action
situation its row fires on.

**S3 — rule 8, authoring.md § Writing for the reader you actually have.** packs.md
:39-41 is 228 characters against the 200 limit for an instruction-file bullet. The
exception must stay in the bullet (§ Two instructions may not disagree), so the fix is
a shorter wording, not a split.
