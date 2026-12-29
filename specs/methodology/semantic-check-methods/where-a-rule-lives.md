## Where a Rule Lives

This reading tests rule placement and duplication separately. A rule can belong in its file and still be stated twice. [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Classification of Reading Checks`](/specs/methodology/semantic-check-methods/reading-units.md#classification-of-reading-checks) identifies the question and evidence for each check.

**Who gathers the statements.** A reader outside an audit gathers them itself. It lists every statement of a rule, in the files it is given and in the files that state the rules, [`specs/AGENTS.md`](/specs/AGENTS.md) and [`specs/methodology/`](/specs/methodology), before it judges any of them. Whether a rule already has a home cannot be answered about the first file until the last file has been read. A reader that judges as it goes ends up sampling. An audit's reader gathers nothing. Each of its judgments names one unit, or one unit with one place the search found saying the same as a passage of the unit, as [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives this check. It judges the unit alone for a rule in the wrong file and for a rule stated twice within the unit. It judges the unit with the place for whether the two state one rule, and if so which of them is its home.

**Within a file and within a section too.** A duplicate inside one section is the one this check misses most often. The two copies are read as one passage in one sitting, and one passage does not seem to disagree with itself. See example [`§ Where a Rule Lives § Example of restating a table in prose`](#example-of-restating-a-table-in-prose). Counting the places catches it. A rule found in two files is often in three.

**A citation that adds too much, and a citation that is missing.** A passage may cite another file's rule and then add more than [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) lets a citing place add. Because the citation is there, the addition looks like it follows the rule. The addition is a finding. The opposite case looks like nothing at all: a passage that builds on another file's rule, or directs work under it, and names no home for the rule. That passage is a finding too.

**A sentence that cites too much.** [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) gives the pattern a citing sentence follows. A sentence citing more than one rule breaks the pattern, and is a finding. So is a sentence saying both how a cited rule applies at its place and why the rule matters there.

**Several cases in one sentence.** At a rule's home, the reader reads each sentence stating a rule for one that holds more than one case of it, or more than one rule, as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact § One Case to a Sentence`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-case-to-a-sentence) has it. A finding names each case the sentence holds.

**An outside standard.** [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference`](/specs/methodology/sourcing-and-citation/external-reference.md#external-reference) gives a registered standard's version and link one home, its record. So a version or a link stated anywhere else is a second home. A section that adopts a standard, or maps onto one, without citing the standard's record names no home for it. The reader also reads the register, [`specs/methodology/external-references.md § External References`](/specs/methodology/external-references.md#external-references), against [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference`](/specs/methodology/sourcing-and-citation/external-reference.md#external-reference), for:
- a standard the canon relies on and does not register, or one registered that the same section would not register;
- a record whose URL does not reach the version or revision it names, where the reader can fetch the URL;
- a record whose Access disagrees with its URL;
- a paid standard whose meaning the canon relies on without stating it in its own words, against [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference § Reliance on a Standard's Text`](/specs/methodology/sourcing-and-citation/external-reference.md#reliance-on-a-standards-text);
- a form the canon invents where a registered or a published standard fits, against [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference § Which Form a Need Takes`](/specs/methodology/sourcing-and-citation/external-reference.md#which-form-a-need-takes);
- a departure from a standard with no row in its mapping, against [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard`](/specs/methodology/sourcing-and-citation/external-reference.md#a-mapping-onto-a-standard).

**Product and technical.** The reader never compares the two sides with each other for a duplicate. [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical) gives the reason.

**An overview's restatements.** An `architecture.md` restates its own directory because [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) tells it to. [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views) says neither an overview nor a diagram is a second home. So those restatements are no findings. See example [`§ Where a Rule Lives § Example of reporting an overview for summarizing its own tree`](#example-of-reporting-an-overview-for-summarizing-its-own-tree). Some restatements are still findings, and are easy to miss while the rest are set aside: an `architecture.md` that repeats itself, and one that restates something outside both its own tree and what [`specs/methodology/spec-placement/index-architecture-detail.md § What an Overview Describes`](/specs/methodology/spec-placement/index-architecture-detail.md#what-an-overview-describes) names for it.

**The fix.** Where a duplicate is real, the test of [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) chooses the home. That section also places a rule several places use. The other copies become citations. [`specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed`](/specs/methodology/sourcing-and-citation/which-references-are-allowed.md#which-references-are-allowed) forbids some citations, as it does for an application spec restating a methodology rule. There the restatement is cut back to the spec's own content.

**Known limits.** An audit's reader is handed only the places [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) has the search offer for each passage of a unit. [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) says which passages a search by meaning does not rank. A rule restated far away, in words the search ranks lower, is handed to no reader and is missed.

### Example of restating a table in prose

#### Example Introductions

**Records:**
  - **Name:** restating-a-table-in-prose \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Keep the table as the sole statement of its rule. \
    **Warning Sign:** The new fact makes the repeated rule read like a continuation. \
    **Consequence:** A later edit can change one copy and leave the other stale.

#### Specimen

The paragraph repeats the table's rule while adding another fact.

### Example of reporting an overview for summarizing its own tree

#### Example Introductions

**Records:**
  - **Name:** reporting-an-overview-for-summarizing-its-own-tree \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Check the allowed scope of an overview before reporting repetition. \
    **Warning Sign:** The finding rests on the volume of restatement alone. \
    **Consequence:** The proposed fix would remove facts the overview must convey.

#### Specimen

A reviewer reports an overview for restating half its directory. Every fact summarized belongs to its tree.
