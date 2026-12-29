## Whether the Home Holds the Fact

This check reads whether a cited section still states what each passage citing it says it states, as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) requires. See example [`§ Whether the Home Holds the Fact § Example of testing an attribution against its source`](#example-of-testing-an-attribution-against-its-source). The check also looks for a bare citation that needed more.

**Why it gets left out.** This check finds the most and is the easiest to skip, because every sign of the defect looks fine. The heading exists. The citing passage reads as correct, because it says what it means. The cited section reads as correct, because a missing sentence does not show. The defect shows only when the two files are read together, since each is clean by itself.

**A section's claims, taken together.** One file claiming something that is not there looks like that file's own loose wording. It takes a second citing passage to show that the cited section is what falls short. So a reader holding passages that cite one section, for an audit or outside one, takes them together. Before opening the section, the reader writes down what each passage says the section states. The reader then reads the section and checks each of those claims off. [`§ Whether the Home Holds the Fact § What the Reader Judges`](#what-the-reader-judges) says what each reader holds and judges.

**Support for an audit answer.** Begin with the cited unit that [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) assigns. A fact in a subordinate section may require opening that section. Name each additional section the judgment relies on under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers`](/specs/methodology/working-files/check-evidence.md#a-readers-answers). The script decides reuse under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer § When a Kept Answer Is Good`](/specs/methodology/working-files/check-evidence.md#when-a-kept-answer-is-good).

**Where a reader outside an audit starts.** A heavily cited section gathers claims faster than anyone reads it again. So the most-cited section is where to start, though not where to stop. Where the reader has a change's diff, the starting set is fixed: every section whose meaning the change altered. A citation written against the old meaning is still a valid citation, and nothing else will find it. The reader starts from the changed sections and works outward from each. [`specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md § A Passage Still Stating Replaced Wording`](/specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md#a-passage-still-stating-replaced-wording) says how a passage still stating a changed section's old wording is found.

**Every direction a citation may point.** A citation between two files on one side counts as much as one between the product side and the technical side. Product to product is where a cited section most often falls short.

**A citing passage's own words.** Where a citing passage says in its own words what the cited section states, the reader reads it for each fault that [`specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source`](/specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md#how-a-summary-distorts-its-source) names.

**A bare citation that needed more.** The reader reads each citing passage it holds as an agent reading only that place would. [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) says when a citing place states how a rule applies there and why, and when a bare citation is enough. The reader judges each citing passage by those sentences. A bare citation reads as correct because nothing in it is wrong, which is why it is missed.

**The shapes of a finding.** Each is fixed on the side that is wrong, as [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) has it. None is fixed by weakening the citation:
- **The cited section never states the rule.** A file cites a section as holding a limit. That section's prose never mentions the limit, and only its scenarios imply it. The prose is what is missing.
- **The cited section states it differently, and the citing passage is right.** A section states a rule too widely. A file citing that section states the rule in its correct, narrower form. When a citing passage is more accurate than the home it cites, the home is out of date, and the citing passage's wording is the best evidence of what the rule should say. Once the home holds the rule, the citing passage keeps its citation and drops its restatement.
- **A fact with no home anywhere.** A mechanism is specified on the technical side, a scenario asserts it, every file assumes it, and no product section states it. [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical) says what the product side states. This check finds the gap because a citation went looking for the fact.

A cited section that never states the rule, and one that states it differently, are the common shapes.

**Known limits.** One fault may be found by this check and by Where a rule lives both. An audit's reader handed one pair of a section alone sees none of the section's other citing passages, and may take a section that falls short for the passage's loose wording.

### What the Reader Judges

For a reference to a script, follow [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Script References`](/specs/methodology/semantic-check-methods/reading-units.md#script-references). Check the scope of each claim before relying on the supplied definitions. If a claim needs more evidence, read and identify that support or leave the judgment open.

What a reader reads and judges is decided by the questions:
- **For an audit?** Whether the reader reads for an audit.
- **A changed section handed?** Whether a targeted audit hands the reader a section the change wrote, with the text it replaced.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** For an audit?, A changed section handed?

| For an audit? | A changed section handed? | Reads | Judges |
|---|---|---|---|
| false | - | a section cited from several places, with every citation of it | whether the section states what each passage says it states. Also judge whether a bare citation needed more |
| true | false | each pair handed of one cited section with one passage citing it, as [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives this check | whether the section states what the passage says it states. Also judge whether a bare citation needed more |
| true | true | the section with the text it replaced | no pair. The reader says what the section no longer states or now states differently, and names the passages citing the section that could rely on that, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](/specs/methodology/design-workflow/design-refactor-refine.md#additional-reading-for-a-changed-rule) has a changed section compared |

### Example of testing an attribution against its source

#### Example Introductions

**Records:**
  - **Name:** testing-an-attribution-against-its-source \
    **Purpose:** Example to follow \
    **Expected Behavior:** Open the exact destination and verify the attributed fact.

#### Specimen

The passage says "X is governed there". The reviewer opens the cited section and checks whether it states X.
