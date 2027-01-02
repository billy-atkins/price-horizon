## Retired Phrase

A design retiring wording records it. So the builder's tools, and not a rereading, find each place the wording stands in the files they read. A phrase the user turned down while steering is recorded too. The design script's `--show-reach` and `--check-retired-wording` find a recorded phrase, in whatever form it takes, a plural and an identifier among them. Each asks for it as [`specs/methodology/working-files/checks-report/search.md § Search § Who Asks for Exact`](/specs/methodology/working-files/checks-report/search.md#who-asks-for-exact) has it ask. Both are run as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) has them run.
- **At drafting.** `--show-reach` lists each place the wording stands. It reads the files as they stand. While a design's uncommitted changes are kept, it reads the files as the last commit held them instead ([`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back)).
- **After the change.** `--check-retired-wording` reports any wording left within the steps' bound or in additional work needed for delivery ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)). The action reads the files as they stand.

Both actions read the operative files and each fixture file within the bound of the design's steps or named by current additional work. A fixture keeping the wording on purpose is named in the phrase's Stays Right. A file within the steps' bound that lies outside Spec of Record's scope is searched as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § How a Search Is Asked`](/specs/methodology/design-workflow/design-refactor-refine.md#how-a-search-is-asked) has it searched.

A design's retired wording sits in its record section of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Retired Phrases \
**Reference Key:** Phrase

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Phrase | true | true | | text | a word or phrase the design stops using in one sense |
| Replacement | false | true | | text | what the design uses instead |
| Stays Right | false | false | none | text | the Spec of Record address of each file or section the phrase stays right in, separated by semicolons |
