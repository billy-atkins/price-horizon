## Semantic Check Methods

A semantic check ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is made by reading. This document says how each semantic check that more than one skill needs is made: how its reader finds what to judge, what is easy to miss, how the reader judges, and how a finding is fixed. It is written for a reader who has been given files to read.

This document leaves to where the reader's run is set which files the reader is given, where the reader's candidate lists come from, and what the reader reports. It states no rule the files must follow. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) says where each check's entry is found, and the entry names the sections whose rules the check reads the files against. A check's text here cites a section only where one of its judgments uses that section's rule.

For a specification reading, follow its subsection under [`§ Semantic Check Methods § Specification Reading Checks`](#specification-reading-checks). Read the implementation using [`specs/methodology/semantic-check-methods/code-against-its-specs.md § The Code Against Its Specs`](/specs/methodology/semantic-check-methods/code-against-its-specs.md#the-code-against-its-specs). Compare the technical overview with that implementation using [`specs/methodology/semantic-check-methods/technical-overview-against-the-code.md § The Technical Overview Against the Code`](/specs/methodology/semantic-check-methods/technical-overview-against-the-code.md#the-technical-overview-against-the-code).

**Reading in full.** The reader reads in full what it is given: the files themselves, or, in a targeted audit, the units its assignment names, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has each check read. The reader reads them as [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure) has a file read. Headings alone, an earlier read and memory are not enough. A summary built from headings and memory misses the largest gap in what it summarizes.

**The source beside the passage.** Some checks compare a passage with the text it restates. The reader opens that text and reads the two side by side. Reading the passage alone shows only that it reads well, and a restatement always reads well. The defect shows only with the source beside it.

**Finding the places to read.** Use the project search for citations, terms, code structures, similar passages and patterns of form. Search the revision and scope assigned to the check. Read the files and the related passages its method requires. A candidate list guides this reading. A ranked result, a search that could not finish or a list that found nothing leaves every outstanding reading due.

**The side that is wrong.** A finding names the rule it breaks and the place breaking it. Where two places disagree, the reader says which one is wrong, since the fix goes there.

### How a Summary Distorts Its Source

A summary shortens its source. Each clause that turns a paragraph into a phrase can say something the source does not. An overview has to shorten, as [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) has an `architecture.md` describe its tree in its own words. A diagram shortens too, and so does a passage that says in its own words what another section states. The ways shortening goes wrong, the most common first:
- **A dropped condition that mattered.** See example [`§ Semantic Check Methods § How a Summary Distorts Its Source § Example of a comparison that drops a condition`](#example-of-a-comparison-that-drops-a-condition).
- **A default turned into the only way.** See example [`§ Semantic Check Methods § How a Summary Distorts Its Source § Example of a summary that erases an alternative`](#example-of-a-summary-that-erases-an-alternative).
- **A count given where the source lists.** See example [`§ Semantic Check Methods § How a Summary Distorts Its Source § Example of a summary that closes an open list`](#example-of-a-summary-that-closes-an-open-list).
- **A reference left pointing at nothing.** See example [`§ Semantic Check Methods § How a Summary Distorts Its Source § Example of a comparison with a missing reference`](#example-of-a-comparison-with-a-missing-reference).

The reader takes each clause of the summary with its source open and asks two questions. What did the source say that the clause does not? Does the difference change what a reader concludes?

The checks that read for these faults are [`specs/methodology/semantic-check-methods/directory-summary-currency.md § Directory Summary Currency`](/specs/methodology/semantic-check-methods/directory-summary-currency.md#directory-summary-currency), [`specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency`](/specs/methodology/semantic-check-methods/diagram-currency.md#diagram-currency), and [`specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md § Whether the Home Holds the Fact`](/specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md#whether-the-home-holds-the-fact) wherever a citing passage says in its own words what the cited section states. The other checks compare no two versions of one passage, so they do not read for them.

#### Example of a comparison that drops a condition

##### Example Introductions

**Records:**
  - **Name:** summary-drops-condition \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** The shortened claim retains the condition limiting its source. \
    **Warning Sign:** The restriction on carrying X disappears. \
    **Consequence:** The summary promises a case the source excludes.

##### Specimen

The source describes a capability that works "though never carrying X". The summary simply says it works.

#### Example of a summary that erases an alternative

##### Example Introductions

**Records:**
  - **Name:** summary-erases-alternative \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** The reader can distinguish the default path from other available paths. \
    **Warning Sign:** An alternative allowed in the source disappears. \
    **Consequence:** The reader can mistake a default for the only permitted path.

##### Specimen

The source calls one path the default. The summary says it is how the thing works.

#### Example of a summary that closes an open list

##### Example Introductions

**Records:**
  - **Name:** summary-closes-list \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** The summary preserves the range of behaviors its source admits. \
    **Warning Sign:** The count presents a partial list as exhaustive. \
    **Consequence:** The third behavior disappears from the reader's understanding.

##### Specimen

The source names two behaviors and points to a third elsewhere. The summary calls them "two ways".

#### Example of a comparison with a missing reference

##### Example Introductions

**Records:**
  - **Name:** summary-orphaned-reference \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** A comparison identifies the reference quantity. \
    **Warning Sign:** The comparison refers to an unidentified window. \
    **Consequence:** The reader cannot determine the interval being compared.

##### Specimen

The shortened text keeps "than that window allows" after removing the clause that named the window.

### A Passage Still Stating Replaced Wording

A change to what a section states leaves places of these kinds to read again, each kind taking a search of its own, made by [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope):
- **By citation.** A search for the changed section's citers gathers every citation of it. This finds each passage that cites it. It does not find a passage that restates the fact and cites nothing.
- **By wording.** A search by terms for a distinctive phrase from the wording the change replaced finds that phrase in whatever form it takes. This finds each passage still stating the old fact in its words, whether or not the passage cites anything.
- **By meaning.** A search by meaning for the fact the change replaced ranks the passages saying it in other words, which neither other search finds. It gives a part of a ranking and never every such passage, and [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) gives what one does not find, so its answer is not taken for every place.

The reader makes each search, because each finds what the others miss. A passage that restates without citing is common in the places meant to follow a change: a diagram, the prose of an `architecture.md`, and a table row showing a rule stated elsewhere. A search by citation alone can come back clean while copies of the old wording still stand in a paragraph and in a diagram's node, neither of them citing anything.

### Specification Reading Checks

For candidate-based readings, use the candidates supplied by the executing workflow. What each reading reads, in each kind of audit, is as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has it read.

These readings identify the scopes each check reads, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has a reading audit's Reads name them, and the governing rules for each check. Each row also declares the reading's reach, as that section has a reading audit's reach declared.

**Reference Key:** Audit \
**Required:** Reads, Reach, Enforces

| Audit | Reads | Reach | Enforces |
|---|---|---|---|
| Directory summary currency | `canon-specs`, `application-specs` | `compared` | [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views), [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail), [`specs/methodology/spec-placement/index-architecture-detail.md § What an Overview Describes`](/specs/methodology/spec-placement/index-architecture-detail.md#what-an-overview-describes), [`specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope`](/specs/methodology/scope/what-spec-of-record-governs.md#the-shape-of-the-scope) |
| Counterpart currency | `application-specs` | `compared` | [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Product and Technical Counterparts`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#product-and-technical-counterparts), [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical), [`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability) |
| Scenario coverage | `application-specs` | `local` | [`specs/methodology/acceptance-scenarios.md § Acceptance Scenarios`](/specs/methodology/acceptance-scenarios.md#acceptance-scenarios), [`specs/methodology/acceptance-scenarios.md § Deciding What to Write`](/specs/methodology/acceptance-scenarios.md#deciding-what-to-write), [`specs/methodology/acceptance-scenarios.md § Keeping a Scenario and Its Prose in Sync`](/specs/methodology/acceptance-scenarios.md#keeping-a-scenario-and-its-prose-in-sync) |
| Where a rule lives | `canon-specs`, `application-specs`, `other` | `canon-wide` | [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact), [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § A Definition and Its Instances`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#a-definition-and-its-instances), [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views), [`specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed`](/specs/methodology/sourcing-and-citation/which-citations-are-allowed.md#which-citations-are-allowed), [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference`](/specs/methodology/sourcing-and-citation/external-reference.md#external-reference), [`specs/methodology/external-references.md § External References`](/specs/methodology/external-references.md#external-references), [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs), [`specs/methodology/scope/what-spec-of-record-governs.md § The Methodology Governs Itself`](/specs/methodology/scope/what-spec-of-record-governs.md#the-methodology-governs-itself) |
| Whether the home holds the fact | `canon-specs`, `application-specs` | `compared` | [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact), [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation) |
| Ordinals and counts | `canon-specs`, `application-specs`, `documentation` | `compared` | [`specs/methodology/spec-style/ordinals-and-counts.md § Ordinals and Counts`](/specs/methodology/spec-style/ordinals-and-counts.md#ordinals-and-counts), [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Referring to Other Text`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#referring-to-other-text) |
| Markup | `canon-specs`, `application-specs`, `documentation`, `other` | `local` | [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields), [`specs/methodology/spec-style/markdown.md § Markdown`](/specs/methodology/spec-style/markdown.md#markdown), [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines), [`specs/methodology/spec-style/markdown.md § Bold Lead-ins`](/specs/methodology/spec-style/markdown.md#bold-lead-ins), [`specs/methodology/spec-style/markdown.md § Emphasis`](/specs/methodology/spec-style/markdown.md#emphasis), [`specs/methodology/spec-style/markdown.md § Literal Text`](/specs/methodology/spec-style/markdown.md#literal-text), [`specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading`](/specs/methodology/sourcing-and-citation/titling-a-heading.md#titling-a-heading) |
| Glossary terms | `canon-specs`, `application-specs`, `documentation` | `compared` | [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary), [`specs/methodology/glossary/writing-an-entry.md § Writing an Entry`](/specs/methodology/glossary/writing-an-entry.md#writing-an-entry), [`specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation`](/specs/methodology/glossary/using-an-abbreviation.md#using-an-abbreviation) |
| Construct choice and form | `canon-specs`, `application-specs` | `compared` | [`specs/methodology/modeling-constructs.md § Purpose`](/specs/methodology/modeling-constructs.md#purpose), [`specs/methodology/modeling-constructs.md § Defining Constructs`](/specs/methodology/modeling-constructs.md#defining-constructs), [`specs/methodology/modeling-constructs.md § Constructs`](/specs/methodology/modeling-constructs.md#constructs), [`specs/methodology/modeling-constructs.md § Time`](/specs/methodology/modeling-constructs.md#time), [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which), [`specs/methodology/expressions.md § Expressions`](/specs/methodology/expressions.md#expressions), [`specs/methodology/expressions.md § Expressions § FEEL`](/specs/methodology/expressions.md#feel), [`specs/methodology/acceptance-scenarios.md § Why a Scenario Is Not a Modeling Construct`](/specs/methodology/acceptance-scenarios.md#why-a-scenario-is-not-a-modeling-construct), [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check), [`specs/methodology/checks.md § Script Check`](/specs/methodology/checks.md#script-check), [`specs/methodology/checks.md § Semantic Check`](/specs/methodology/checks.md#semantic-check) |
| Placement | `canon-specs`, `application-specs` | `compared` | [`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes), [`specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion`](/specs/methodology/spec-placement/kebab-case-conversion.md#kebab-case-conversion), [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure), [`specs/methodology/spec-placement/naming-a-capability-domain.md § Naming a Capability Domain`](/specs/methodology/spec-placement/naming-a-capability-domain.md#naming-a-capability-domain), [`specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure`](/specs/methodology/spec-placement/product-module.md#project-structure), [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack), [`specs/methodology/spec-placement/environments.md § Environments`](/specs/methodology/spec-placement/environments.md#environments), [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question) |
| Finished style | `canon-specs`, `application-specs`, `documentation`, `other` | `compared` | [`specs/methodology/spec-style/what-a-finished-spec-reads-like.md § What a Finished Spec Reads Like`](/specs/methodology/spec-style/what-a-finished-spec-reads-like.md#what-a-finished-spec-reads-like), [`specs/methodology/spec-style/what-a-finished-spec-reads-like.md § Trade-offs Are Not Journey Language`](/specs/methodology/spec-style/what-a-finished-spec-reads-like.md#trade-offs-are-not-journey-language), [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose), [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why), [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation), [`specs/methodology/scope/form-templates.md § Form Templates`](/specs/methodology/scope/form-templates.md#form-templates), `specs/methodology/spec-placement/design-decision.md § Design Decision` |
| Agent agnostic | `canon-specs`, `other` | `local` | [`specs/methodology/scope/agent-agnostic.md § Agent Agnostic`](/specs/methodology/scope/agent-agnostic.md#agent-agnostic) |
| Skill form | `canon-specs`, `fixture-files` | `compared` | [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill), [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#citing-from-code), [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills), [`specs/methodology/skills/registered-skills.md § Registered Skills`](/specs/methodology/skills/registered-skills.md#registered-skills), [`specs/methodology/working-files/main.md § The Working Files`](/specs/methodology/working-files/main.md#the-working-files), [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check), [`specs/methodology/checks.md § The Areas of Checking`](/specs/methodology/checks.md#the-areas-of-checking), [`specs/methodology/code-reading-checks.md § Code Reading Checks`](/specs/methodology/code-reading-checks.md#code-reading-checks), [`specs/methodology/audit-script-checks.md § Audit Script Checks`](/specs/methodology/audit-script-checks.md#audit-script-checks) |
| Working-file form | `working-files` | `local` | [`specs/methodology/working-files/main.md § The Working Files`](/specs/methodology/working-files/main.md#the-working-files), [`specs/methodology/working-files/main.md § A Follow-up`](/specs/methodology/working-files/main.md#a-follow-up), [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields), [`specs/methodology/spec-style/markdown.md § Markdown`](/specs/methodology/spec-style/markdown.md#markdown), [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) |
| Diagram currency | `canon-specs`, `application-specs` | `compared` | [`specs/methodology/modeling-constructs.md § Diagrams`](/specs/methodology/modeling-constructs.md#diagrams), [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views) |
| Principles held | `canon-specs`, `application-specs` | `canon-wide` | [`specs/AGENTS.md § Constitutional Principles`](/specs/AGENTS.md#constitutional-principles) |
| Feedback received | `canon-specs` | `canon-wide` | [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) |

Each audit reads its unit against every rule that the sections in its Enforces column state, or against the part of a section that the audit's text names ([`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills)). The method of each audit, in this section's subsections, specifies what its reading examines. Each method identifies any limits on the part of a section it reads and the work the script performs.

#### Directory summary currency

This audit's reading is made as [`specs/methodology/semantic-check-methods/directory-summary-currency.md § Directory Summary Currency`](/specs/methodology/semantic-check-methods/directory-summary-currency.md#directory-summary-currency) has it. The specification audit excludes code when checking what a directory overview describes beyond the directory. Of [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views), this audit reads the table's rows of a directory's own `architecture.md` and of a directory's `index.md` row.

#### Where a rule lives

This audit's reading is made as [`specs/methodology/semantic-check-methods/where-a-rule-lives.md § Where a Rule Lives`](/specs/methodology/semantic-check-methods/where-a-rule-lives.md#where-a-rule-lives) has it, one pass for each unit. Of [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views), this audit reads the statement that a view is never a second home. Of [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact), the bare citation owing its application or its reason is Whether the home holds the fact's to find. This audit reads the rest.

#### Whether the home holds the fact

This audit's reading is made as [`specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md § Whether the Home Holds the Fact`](/specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md#whether-the-home-holds-the-fact) has it. The script clears a citation whose heading resolves, and decides nothing of what the heading's section states.

Of [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation), [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Referring to Other Text`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#referring-to-other-text) is Ordinals and counts' to read, and the paragraph on where a citation sits is Finished style's. This audit reads the rest. Of [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact), this audit reads only the sentences on when a citing place states a rule's application and its reason, and on when a bare citation is enough. An audit's Enforces cell is the citation the audit runs from, and never one that only routes or lists.

The reading starts as [`specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md § Whether the Home Holds the Fact`](/specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md#whether-the-home-holds-the-fact) has it start. A targeted audit's diff is its change since the run's base, and a full audit's is the uncommitted changes against the last commit, where the project holds any.

#### Ordinals and counts

Read the candidates supplied for the current scope. The reading is made as [`specs/methodology/semantic-check-methods/ordinals-and-counts.md § Ordinals and Counts`](/specs/methodology/semantic-check-methods/ordinals-and-counts.md#ordinals-and-counts) has it. Of [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation), this audit reads only [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Referring to Other Text`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#referring-to-other-text). A violation the script's patterns missed is reported like any other, and its phrasing is a candidate for a new pattern.

#### Markup

The script decides where bold and italic may appear, a field's form and key, a block of fields' line endings and its lists' indentation, where a blank line falls, a run of backticks, and a heading's form. The audit candidate list includes each backtick span holding a capital letter and no punctuation that matches no heading, field key, or text a fenced example in the project holds. It also lists each italic span of more than a few words. The reading of what the script cannot judge is made as [`specs/methodology/semantic-check-methods/markup.md § Markup`](/specs/methodology/semantic-check-methods/markup.md#markup) has it.

#### Glossary terms

The audit candidate list includes each line outside the glossary where a glossary term, or one of the term's other names, seems to be defined. The reading is made as [`specs/methodology/semantic-check-methods/glossary-terms.md § Glossary Terms`](/specs/methodology/semantic-check-methods/glossary-terms.md#glossary-terms) has it. The script cannot recognize an abbreviation the house coins.

#### Construct choice and form

The script decides each declared construct's structure ([`specs/methodology/audit-script-checks.md § Audit Script Checks`](/specs/methodology/audit-script-checks.md#audit-script-checks)). It lists as candidates each Decision Table whose cells do not settle that every case matches a row, each Decision Table a cell of which tests against a fact or in another of FEEL's forms, and each Decision Table condition whose values are words only its table names. It lists each exclusive choice a guard of which compares a fact with another or is in another of FEEL's forms, and each table shaped as a construct's with no declaration. It lists each Algorithm step that is no comparison, computation, run or loop and holds `otherwise` or `if`, and each Algorithm or DAG whose Runs When holds words besides its citations. It also lists each loop written `in any order` or `in an order the system leaves open`, and each construct extending another by its Extends field. The script knows every type the specs declare.

This audit reads those candidates, and every rule of the sections it enforces that the script does not decide, as [`specs/methodology/semantic-check-methods/construct-choice-and-form.md § Construct Choice and Form`](/specs/methodology/semantic-check-methods/construct-choice-and-form.md#construct-choice-and-form) has the reading made. The builder takes this reading's report in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. Of the tables it reports as the wrong construct, the builder's triage tells which a design wrote.

Of [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check), [`specs/methodology/checks.md § Script Check`](/specs/methodology/checks.md#script-check) and [`specs/methodology/checks.md § Semantic Check`](/specs/methodology/checks.md#semantic-check), this audit reads each record type's declaration, what the sections say of the two concrete types, and what [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) says a record's fields leave out. Skill form reads the rest of [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check): what a check is, a candidate list, the checks taking no record, where a check stands, the tables of checks, a reading audit's reach and naming a check where it runs.

#### Placement

This audit's reading is made as [`specs/methodology/semantic-check-methods/placement.md § Placement`](/specs/methodology/semantic-check-methods/placement.md#placement) has it, a directory at a time.

#### Finished style

Of [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation), this audit reads only the paragraph on where a citation sits. The audit candidate list includes each line holding a phrase the Example column of [`specs/methodology/spec-style/what-a-finished-spec-reads-like.md § What a Finished Spec Reads Like`](/specs/methodology/spec-style/what-a-finished-spec-reads-like.md#what-a-finished-spec-reads-like)'s table quotes, each long sentence of chained clauses, and each path into the application specs in the methodology, [`specs/AGENTS.md`](/specs/AGENTS.md), the main file of [`specs/`](/specs) or [`specs/architecture.md`](/specs/architecture.md). It also counts, for each file, the places [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose) has a reader test in a sentence of prose:
- a term of its tables of words;
- a contraction;
- a curly quotation mark;
- a comma that may splice two statements;
- a contrast;
- a trailing clause;
- a reason ending a long sentence;
- a chain of "its";
- "never" with "always";
- a paragraph whose sentences average long or hold no short one;
- a paragraph holding more than one semicolon.

In the skills too, the script counts each sentence carrying more than one citation. It also counts each citation inside its clause: one that neither closes its clause, nor stands in parentheses, nor opens its sentence, nor follows "as". `--detail` lists each one. The script lists nothing in a table or a heading.

The reading is made as [`specs/methodology/semantic-check-methods/finished-style.md § Finished Style`](/specs/methodology/semantic-check-methods/finished-style.md#finished-style) has it. A rule's why is read as [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why) has a why owed. For a choice between alternatives, apply `specs/methodology/spec-placement/design-decision.md § Design Decision`. The skills are Skill form's to read for an example drawn from the application specs, through [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill).

#### Working-file form

Of [`specs/methodology/working-files/main.md § The Working Files`](/specs/methodology/working-files/main.md#the-working-files), the paragraphs on a skill's scratch space, on its serving process's folder and on its plans are Skill form's to read. This audit reads the rest. It reads [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) and [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) only as they reach the follow-up file defined in [`specs/methodology/working-files/main.md § A Follow-up`](/specs/methodology/working-files/main.md#a-follow-up), as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has an audit name the part of a section it reads. `--check-scope` reads no working file, so this audit runs the checks [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) gives a block of fields and the check [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) gives a blank line over that file itself, by running `--check-layout` on the follow-up file. It reads no plan, as [`specs/methodology/working-files/main.md § A Design Document`](/specs/methodology/working-files/main.md#a-design-document) has it. What is easy to miss: a follow-up leaning on a temporary file, a design's report among them, which the Body row of [`specs/methodology/working-files/main.md § A Follow-up`](/specs/methodology/working-files/main.md#a-follow-up) bars, since a design's folder is deleted as the design finishes and a skill clears its output once it is stale.

#### Diagram currency

Run this audit only once the script's diagram check passes. If the check fails, the work is fixing the citations, and there is nothing yet to compare. The reading is made as [`specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency`](/specs/methodology/semantic-check-methods/diagram-currency.md#diagram-currency) has it, the diagram rendered through [`.ai/skills/author-mermaid-diagram/`](/.ai/skills/author-mermaid-diagram). Of [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views), this audit reads the table's row of a diagram.

#### Principles held

This audit makes each semantic check whose Carried Out By names it, among those standing under [`specs/AGENTS.md § Constitutional Principles`](/specs/AGENTS.md#constitutional-principles) and under each principle. The reading is made as [`specs/methodology/semantic-check-methods/principles-held.md § Principles Held`](/specs/methodology/semantic-check-methods/principles-held.md#principles-held) has it.

#### Feedback received

This audit makes each semantic check whose Carried Out By names it, among those standing under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). It reads the files as they stand, whoever wrote them, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has an audit name no design. The reading is made as [`specs/methodology/semantic-check-methods/feedback-received.md § Feedback Received`](/specs/methodology/semantic-check-methods/feedback-received.md#feedback-received) has it.

#### Agent agnostic

The audit candidate list includes each line naming a vendor, a model or a tool-specific path. The reading is made as [`specs/methodology/semantic-check-methods/agent-agnostic.md § Agent Agnostic`](/specs/methodology/semantic-check-methods/agent-agnostic.md#agent-agnostic) has it.

#### Skill form

The script decides a registered skill's front matter, its script names and its `## Workflow` heading. It finds a step citing each section stating operating rules. It resolves each canon-spec annotation in the skills' scripts and the code they share: the annotation's form, its target, a check's record among them, and its order. Whether each unit of the audit's own checks cites the section its row of [`specs/methodology/audit-script-checks.md § Audit Script Checks`](/specs/methodology/audit-script-checks.md#audit-script-checks) names, or its check's record, is read here. It reports each Script Check record no annotation cites, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: script-check-carried-out]`](/specs/methodology/skills/authoring-a-skill.md#script-checks) has it. `--list-candidates` lists each import from outside the set a script may import, each long sentence and each path into the application specs.

The mechanical pre-pass excludes fixture files. The assignment identifies each fixture and its readers for the Skill form judgment. What the files alone decide of them is checked with each run of the tests, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) has those checks made. A canon-spec annotation in a test is among what those checks read, and this script counts none as a unit carrying a check out.

The rest is read as [`specs/methodology/semantic-check-methods/skill-form.md § Skill Form`](/specs/methodology/semantic-check-methods/skill-form.md#skill-form) has the reading made. The script takes any Workflow step citing a section stating operating rules for the step carrying its rules out, so whether the step does carry them out is read here. Among the skills' accounts of their scripts, the rows of [`specs/methodology/audit-script-checks.md § Audit Script Checks`](/specs/methodology/audit-script-checks.md#audit-script-checks) are read against what the script checks.

This audit's Reads name `fixture-files`, so it reads the fixture files too. It reads each file of the tests that is no fixture file, each fixture file with the tests reading its fixtures, and the index of the fixture files, against [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests). That method says how each is read, and how the tests reading a fixture are found.

Of [`specs/methodology/working-files/main.md § The Working Files`](/specs/methodology/working-files/main.md#the-working-files), this audit reads the paragraphs on a skill's scratch space, on its serving process's folder and on its plans. It reads them against what the skill's text says of where the skill's output, its serving process's files and its plans go. Working-file form reads the rest.

#### Counterpart currency

This audit's reading is made as [`specs/methodology/semantic-check-methods/counterpart-currency.md § Counterpart Currency`](/specs/methodology/semantic-check-methods/counterpart-currency.md#counterpart-currency) has it.

#### Scenario coverage

This audit's reading is made as [`specs/methodology/semantic-check-methods/scenario-coverage.md § Scenario Coverage`](/specs/methodology/semantic-check-methods/scenario-coverage.md#scenario-coverage) has it.

### Reading Units

What a check reads in each kind of audit is as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has it read. Where that has a check read the whole of its sub-scopes, each audit reads one unit at a time, the unit this table gives it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Audit

| Audit | Unit |
|---|---|
| Directory summary currency | the tree rooted at a directory owning an `architecture.md`, and what its overview describes beyond its directory, code aside, plus each `index.md` beneath it |
| Counterpart currency | per product file, and each technical file no product file's `technical-specs` names |
| Scenario coverage | per product file |
| Where a rule lives | per unit: `AGENTS.md`, [`specs/AGENTS.md`](/specs/AGENTS.md), the main file of [`specs/`](/specs), [`specs/architecture.md`](/specs/architecture.md), [`specs/methodology/`](/specs/methodology), [`specs/application/product/`](/specs/application/product), [`specs/application/technical/`](/specs/application/technical), each skill's files |
| Whether the home holds the fact | per cited section, taking every citation into it in one pass |
| Ordinals and counts | everything in the script's scope |
| Markup | everything in the script's scope |
| Glossary terms | everything in the script's scope, the glossary among it |
| Construct choice and form | every spec, [`specs/AGENTS.md`](/specs/AGENTS.md), and each skill's files, every form template aside, a skill's or the core canon's |
| Placement | per directory, its `index.md` and every file in it, with the product `architecture.md` for the product side |
| Finished style | the specs and the documentation, and, for [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose), both `AGENTS.md` files, and, for [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why), both `AGENTS.md` files and every skill, and, for where a citation sits, every skill |
| Agent agnostic | both `AGENTS.md` files, each registered skill, the project's `.gitignore`, and the helpers the root `AGENTS.md` names |
| Skill form | [`specs/methodology/skills/registered-skills.md`](/specs/methodology/skills/registered-skills.md), [`specs/methodology/skills/authoring-a-skill.md`](/specs/methodology/skills/authoring-a-skill.md), each registered skill, the code the skills share, each file of the tests that is no fixture file, each fixture file with the tests reading its fixtures and the index of the fixture files, the states of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work), the Check Role records of [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles), and each section a record section of `Script Checks` or `Semantic Checks` stands under |
| Working-file form | the follow-up file defined in [`specs/methodology/working-files/main.md § A Follow-up`](/specs/methodology/working-files/main.md#a-follow-up) |
| Diagram currency | per diagram, with every section its Sources list names |
| Principles held | every spec, [`specs/AGENTS.md`](/specs/AGENTS.md) and each skill's files, each check it makes reading them by the Unit its record gives |
| Feedback received | every Markdown file of the methodology, [`specs/AGENTS.md`](/specs/AGENTS.md) and each skill, the tests' folder aside, each check it makes reading them by the Unit its record gives |

[`specs/architecture.md`](/specs/architecture.md) roots the tree over the whole of [`specs/`](/specs), so a directory summary run over it reaches `specs/index.md` and `specs/application/index.md`. `specs/index.md` sits above every other architecture-rooted tree, and `specs/application/index.md` above the application's.
