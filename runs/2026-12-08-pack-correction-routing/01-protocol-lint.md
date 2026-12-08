REPORT 2026-12-08-pack-correction-routing/01
status:      DONE
verdict:     FAIL

changed:
  - none

verification:
  command:   claude plugin validate C:/projects/investments/.agentic/plugins/agentic-core
  result:    PASS
  detail:    validate: Validation passed, 0 errors. Lint: 14 BLOCKING (1 packs.md, 13 frontend pack), 2 SHOULD_FIX, 1 UNVERIFIED. Anchor: authoring.md (subject is not authoring.md); pack diff vs los-tres HEAD cee1d46, paragraph by paragraph.

contract_notes:
  - none

pack_corrections:
  - none

handoff:
  - BLOCKING F1 rule 9 — protocol/packs.md:39-40 states "a new fact goes in the topic section" for every new fact; its exception sits in a separate bullet (:41-42) and :39 does not say which cases it covers. see § Findings
  - BLOCKING F2 rule 2 — frontend.md:29-31 ("A correction lands in the topic section...") restates packs.md:39-42 inside a pack and already drifts: it names 2 of the 5 always-read sections. Fix: delete lines 29-31. see § Findings
  - BLOCKING F3 rule 6 — frontend.md:147 "The home's live results (S19.4)" carries hazards for any client component (hydration tree shape, focus state as CSS, first z-index, allowed fetch( files). Return it to Layout. see § Findings
  - BLOCKING F4 rule 6 — frontend.md:151 "A second car control on a page" bites any page that adds a car control (CategoryCarAction is one); the Home row cannot fire for it. Return it to Layout.
  - BLOCKING F5 rule 6 — frontend.md:105 "A chip list with an overflow control" is a reuse fact (splitOverflow) for any chip list, home and product chips included. Return it to Layout.
  - BLOCKING F6 rule 6 — frontend.md:107 "The chip classes" is a reuse inventory: a chip reused elsewhere composes from CategoryFilters.module.css; a lane outside listings never reads it. Return it to Layout.
  - BLOCKING F7 rule 6 — frontend.md:115 "A 64rem hide of a button that composes" is a sheet-order specificity hazard for any button composing CategoryEmpty .home (FitBanner link, CategoryCarAction). Return it to Layout.
  - BLOCKING F8 rule 6 — frontend.md:117 "A note in the neutral notice tint" is a reuse and specificity fact for a note on any page. Return it to Layout.
  - BLOCKING F9 rule 6 — frontend.md:121 "A row state that follows a child" is a general convention (:has() on the row, not a TSX class) with ProductCard as example. Return it to Layout.
  - BLOCKING F10 rule 6 — frontend.md:127 "Listings with a car (S5.8)" opens with the useId rule for any component needing an aria id (useId is used in admin, CarPickerDialog, HomeSteps). Return it, or that sentence, to Layout.
  - BLOCKING F11 rule 6 — frontend.md:133 "ProductAttributes (S19.13)" holds the reuse rule for any details control with the VehicleList look (ListingCard card-more is one). Return it to Layout.
  - BLOCKING F12 rule 6 — frontend.md:137 "A sticky column capped only while stuck" is a technique whose trigger (building a sticky element) no order states. Return it to Layout.
  - BLOCKING F13 rule 6 — frontend.md:24 Shop lines row does not fire on an order adding a /go link outside its files and pages, yet :141 holds "GoLink, the one /go anchor". Fix: add "or your order adds a link to /go" to the row.
  - BLOCKING F14 rule 6 — frontend.md:135 states ProductGrid's labelledBy prop in § Product page, whose row (:23) omits ProductGrid; only the Listing pages row (:22) fires on it. Fix: add ProductGrid to the :23 row.
  - SHOULD_FIX S1 rule 8 — frontend.md:171 points to "the S4.2 bullet below", which now sits in conditional § Admin (:232). Name the section: "(§ Admin, the S4.2 bullet)".
  - SHOULD_FIX S2 rule 8 — packs.md:41 opens "It", so the bullet reads only with the one above it; the F1 merge removes this.
  - Index completeness: all 11 sections are in the Always-read line or a row; no fact appears in two sections; no moved paragraph disagrees with an always-read one.
  - Wording: the diff only moves paragraphs, cuts two (:131/:97 and :153/:99) at a sentence boundary, adds 5 rows and the routing sentence; no other wording changed.

skill_calls:
  - none

risks:
  - UNVERIFIED: that the name prefixes in the five new rows (:22-26) cover every file each topic section governs; I confirmed the named paths and files exist, not that no other file falls under each topic.

## Orchestrator brief
Verdict FAIL: 14 BLOCKING findings, 2 SHOULD_FIX. All in `handoff`.
- F1: protocol/packs.md, the network edit. Fixed by the main session (authoring.md § Linting a network edit, step 3).
- F2-F14: the los-tres frontend pack. Outside the network edit; the owner of that pack fixes them.
- F3-F12 name ten moved paragraphs, by their first words, that go back to § Layout.
- § Findings below: the rule text cited and what satisfies each finding.

## Findings

**F1 — rule 9, authoring.md § Two instructions may not disagree.**
packs.md:39-40 reads "A new fact goes in the topic section whose index row
names the work it bites, whichever section the entry names." It is unconditional.
:41-42 is its exception (always-read when the fact bites whatever the order
touches). authoring.md: "A rule and its exception are one fact. Splitting them
into separate bullets is fine only when each bullet still says which cases it
covers." :39 does not. A docs lane applying a fact that bites every order reads
:39 as "topic section" and :41 as "always-read allowed".

The bullets also leave two cases open: no row names the work, and the lane
cannot tell. authoring.md § Indexing resolves doubt toward always-read ("When you
cannot tell ... it is always-read"). :41's "only when" resolves it the other way.
F3-F12 show the pack already split in that cheap direction.

Satisfied by one bullet that covers all three cases, for example: "**A new fact
that bites one kind of work goes in the topic section whose row names that
work**, whichever section the entry names. One that bites whatever the order
touches, or that no row fits, or that you cannot place, goes in an always-read
section (`authoring.md` § Indexing a pack or profile)." This does not disagree
with :37, "into the section it belongs in". The new text defines that section.

**F2 — rule 2, authoring.md § One rule, one home.** frontend.md:29-31 is the
packs.md:39-42 rule copied into a pack. The engineer, who reads this pack, does
not apply corrections. The docs lane does, and it reads packs.md. The copy has
already drifted: it names Layout and Next.js and i18n as the only always-read
targets, but the Always-read line (:18) lists five sections. Satisfied by
deleting lines 29-31.

**F3-F12 — rule 6, authoring.md § Indexing a pack or profile.** "Sections that
describe hazards the reader cannot anticipate — gotchas, reuse inventories ...
are always-read", except "a hazard that bites only one kind of work", and "a
hazard that bites whatever the order touches stays always-read." Each paragraph
below was in always-read § Layout before the edit. Each holds a reuse fact or a
hazard whose trigger is not the topic its new row names. Satisfied by moving each
back into § Layout. Splitting the general sentence out instead is the owner's
choice, and it changes wording.

| # | Line | First words | Why it bites beyond the topic |
|---|---|---|---|
| F3 | 147 | "The home's live results (S19.4)" | one tree shape before and after hydration (any client component); focus or emptiness state as sibling CSS; the first `z-index` and the need for one on any floating layer; `live-search.ts` as "the second allowed `fetch(` file" (a seam any new fetch trips) |
| F4 | 151 | "A second car control on a page" | any second car control: CategoryCarAction (:55) is one, on the category page |
| F5 | 105 | "A chip list with an overflow control" | `splitOverflow` reuse for any chip list (HomeDepartments chips, product tags) |
| F6 | 107 | "The chip classes" | "a chip reused elsewhere composes them from there" is addressed to lanes outside listings |
| F7 | 115 | "A 64rem hide of a button that composes" | sheet-order specificity for any button composing `.home` (FitBanner link :131, CategoryCarAction :55) |
| F8 | 117 | "A note in the neutral notice tint" | a neutral note on any page |
| F9 | 121 | "A row state that follows a child" | a general rule (`:has()` on the row, not a second TSX class) |
| F10 | 127 | "Listings with a car (S5.8)" | its first sentence is the useId rule for any component (useId is in admin, CarPickerDialog, HomeSteps, SimilarProducts) |
| F11 | 133 | "`ProductAttributes` (S19.13)" | "A second native details control with the VehicleList look composes ..." is reuse for any details control (ListingCard `card-more`) |
| F12 | 137 | "A sticky column capped only while stuck" | the trigger (building a sticky element) is nothing an order states |

The other moved paragraphs are scoped by their rows and stay where they are.
That covers the rest of § Listing pages, § Product page and § Home page, all of
§ Shop lines, and all of § Admin. Admin's general form and action hazards are
covered by "your order adds or edits a form or a server action".

**F13 — rule 6.** :141 makes GoLink "the one /go anchor". An order that adds a
/go link on the home page, or in any file the :24 row does not name, never reads
it. Guardrail (2), which is always-read, describes the anchor but never names
GoLink, so the lane writes a second anchor. Satisfied by adding "or your order
adds a link to `/go`" to the :24 row, or by naming GoLink in Guardrail (2).

**F14 — rule 6 (and rule 5: findable by the name a lane searches for).** :135
ends with "`ProductGrid` takes optional `labelledBy` ...". It sits in § Product
page, whose row (:23) does not name ProductGrid. An order editing
`ProductGrid.tsx` fires only Listing pages (:22). Satisfied by adding `ProductGrid`
to the :23 row.
