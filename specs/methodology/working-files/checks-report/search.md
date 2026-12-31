## Search

A Search records one search made through [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope). The builder or a cold agent made it, for a check of its own or doing research. The records sit in a report's Searches:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Searches \
**Reference Key:** Search

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Search | true | true | | text | its key. Where a reviewer ran it, the key opens with its Reviewer Reading's key, the name of the reviewer's file, and a hyphen |
| For | false | true | | text | what the search was for: the fact whose home it sought, the defect whose every place it found, or what the research it serves sought. Research seeks a rule's reach, the frame's sweep or what restates a change |
| Navigation | false | false | false | "true", "false" | true only for a lookup used solely to locate text during research |
| Goals | false | true | | text | a list, each item the Name of a design goal ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)) the search serves, or `none` alone, as [`§ Search § When Goals Holds None`](#when-goals-holds-none) decides |
| Kind | false | true | | [`§ Search § Kinds of Search`](#kinds-of-search) | the kind of search made |
| Query | false | true | | text | what was asked, as it was given to the search: a Spec of Record address, a term, a structure with its name, a passage, or, for a search by pattern, a regular expression |
| Exact | false | false | false | "true", "false" | of a search by terms, whether it was asked for exact, as its result states it. [`§ Search § Who Asks for Exact`](#who-asks-for-exact) decides what each search asks |
| Target | false | false | "current-operative-files" | [`§ Search § Search Targets`](#search-targets) | the target the search was run with, one target to a Search. A Search logged under an earlier name of a target holds that name, and [`§ Search § Earlier Names of a Target`](#earlier-names-of-a-target) says which target it is read as |
| Commit | false | false | none | text | the commit its asker named to the search, by its full name, as the search's result holds it |
| Narrowed To | false | where the Target is "working-files", or the search was narrowed | | text | a list, the paths the search was narrowed to. Which paths a tactical fix's Search holds is as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § A Tactical Fix's Searches`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#a-tactical-fixs-searches) decides |
| Requested Window | false | for a research search by meaning | | text | the requested first position and maximum count, both positive integers, written as `start 1 count 40` even for an empty result. The positions the search returned lie within it |
| Ranking Part | false | where the Kind is "meaning" | | text | the part of the ranking read, as the search's result states it. Where it is `none`, the Places are `none` too |
| Snapshot | false | true | | text | the snapshot code the search's result carried, in the form [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) gives one |
| Places | false | true | | text | the places the search gave, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written, `none` where it gave none. A search by meaning gives no more places than its Ranking Part spans |

How a run of a recorded Search reads its files is as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search) has it.

A Search of a report logged before this form stood is read as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § A Logged Report`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#a-logged-report) has it read.

### Kinds of Search

[`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) says what each kind of search finds, and gives the form of its result. Each kind, held by a Search:

**Reference Key:** Search Kind \
**Required:** Gives

| Search Kind | Gives |
|---|---|
| citers | every place |
| cited sections | every place |
| lines | every place |
| terms | every place |
| code structure | every place |
| pattern | every place |
| meaning | a part of a ranking |

### Search Targets

A Search holds the target it answers over. [`§ Search § Which Target a Search Asks`](#which-target-a-search-asks) decides which one a search asks. Where a project has no last commit, the files a commit would hold are the ones the copy [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) describes holds. The targets:

**Reference Key:** Search Target \
**Required:** Files

| Search Target | Files |
|---|---|
| current-operative-files | the operative files as they stand |
| committed-operative-files | the operative files as a commit holds them, or as the copy does |
| current-fixture-files | the fixture files as they stand |
| committed-fixture-files | the fixture files as a commit holds them, or as the copy does |
| working-files | the working files the search is narrowed to |

### Earlier Names of a Target

The design script reads a target's earlier names from the canon, so no code holds one. A Search logged under an earlier name is read as a Search of the target its row gives:

**Reference Key:** Earlier Name \
**Required:** Read As

| Earlier Name | Read As |
|---|---|
| "current-durable-files" | "current-operative-files" |
| "committed-durable-files" | "committed-operative-files" |

### Which Target a Search Asks

A search naming no target reads the operative files. Choose the fixture target under [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs). A search of the working files asks for the working files by name.

Which target a search of the operative files or the fixture files asks, made in a design's work, is decided by its answers to the questions:
- **Earlier files held?** Whether [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives files before the design's work.
- **A last commit?** Whether the project has version control and a last commit.
- **Kept changes in the project?** Whether kept changes stand in the project, whichever design's they are, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has them read.
- **Asked for.** Which files the search is for: the files the design works from, the files before the design's work, or the files of one commit.
- **Files.** Whether it asks for the operative files or the fixture files.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Asked for, Earlier files held?, Kept changes in the project?, A last commit?, Files \
**Annotations:** Why \
**Input Values:**
  - Asked for: "the files the design works from", "the files before the design's work", "the files of one commit"
  - Files: "the operative files", "the fixture files"

| Asked for | Earlier files held? | Kept changes in the project? | A last commit? | Files | Target | Names a commit? | Why |
|---|---|---|---|---|---|---|---|
| "the files the design works from" | true | true | - | "the operative files" | committed-operative-files | false | the files as they stand hold an apply's unfinished writing |
| "the files the design works from" | true | true | - | "the fixture files" | committed-fixture-files | false | the files as they stand hold an apply's unfinished writing |
| "the files the design works from" | true | false | - | "the operative files" | current-operative-files | false | |
| "the files the design works from" | true | false | - | "the fixture files" | current-fixture-files | false | |
| "the files the design works from" | false | - | - | "the operative files" | current-operative-files | false | |
| "the files the design works from" | false | - | - | "the fixture files" | current-fixture-files | false | |
| "the files before the design's work" | true | - | - | "the operative files" | committed-operative-files | false | |
| "the files before the design's work" | true | - | - | "the fixture files" | committed-fixture-files | false | |
| "the files before the design's work" | false | - | - | - | none | false | nothing kept them |
| "the files of one commit" | - | - | true | "the operative files" | committed-operative-files | true | |
| "the files of one commit" | - | - | true | "the fixture files" | committed-fixture-files | true | |
| "the files of one commit" | - | - | false | - | none | false | the project has no commit |

No check confirms that a search asked the target this table gives. [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § The Files a Run Reads`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#the-files-a-run-reads) says what a check reads of the target a Search names.

### When Goals Holds None

A Search names the goals of the design it serves, so a change at the goals finds the searches it reaches. A Search of research names the goals the research was made for. Any other Search names the goals of the part of the design that its check or its tactical fix bears on.

Whether a reviewer's or a triage's Search serves no goal rests on its recorder's word. Which Searches hold `none` is decided by what the Search was made for:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Made for \
**Input Values:**
  - Made for: "navigation in research", "a conclusion or a coverage claim of research", "a reviewer's check or finding resting on a rule alone", "a defect an audit's triage holds and the design did not cause", "a tactical fix each of whose Cause's Findings names no goal in its Affected Goals", "anything else"

| Made for | Goals |
|---|---|
| "navigation in research" | `none` alone, and Navigation is true |
| "a conclusion or a coverage claim of research" | the goals it serves |
| "a reviewer's check or finding resting on a rule alone" | `none` alone |
| "a defect an audit's triage holds and the design did not cause" | `none` alone |
| "a tactical fix each of whose Cause's Findings names no goal in its Affected Goals" | `none` alone |
| "anything else" | the goals it serves |

### Who Asks for Exact

Whether a search by terms asks for exact is decided by what it is for:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Search \
**Annotations:** Why \
**Input Values:**
  - Search: "research's", "the builder's, a reviewer's or another cold agent's own, for its check", "a reader's search by wording for replaced wording", "a round's tactical fix's", "a tactical fix's made outside a round's Causes", "`--check-retired-wording`", "`--show-retired-wording`"

| Search | Asks for exact | Why |
|---|---|---|
| "research's" | false | research asks where the files say something, and a sentence with words between can say it. A place research leaves out is an area no one assessed |
| "the builder's, a reviewer's or another cold agent's own, for its check" | false | it looks for where a fact already stands, to find its home or a second statement of it, so it needs every way the fact is worded |
| "a reader's search by wording for replaced wording" | false | it looks for each passage still stating the old fact, and a passage holding the phrase's words apart can still state it |
| "a round's tactical fix's" | true | the fix starts from a known defect in wording, and its Searches prove it reached every place the defect's exact wording stands. A sentence holding the words apart is other wording that may still use the term, as "the operative and fixture files" uses "operative files". The builder reads such a use for the defect itself, and the Searches hold only the exact wording |
| "a tactical fix's made outside a round's Causes" | false | the fix names no Search and no check holds it to one. So a search the builder makes for it is its own, and finds every place the wording stands, together and apart |
| "`--check-retired-wording`" | true | asked in the design script's code, it proves a retired phrase's exact wording no longer stands. Words standing apart are other wording, which a reader's search by wording reads for the old fact |
| "`--show-retired-wording`" | true | asked in the design script's code, it lists the lines a change must rewrite because they hold the exact wording of the phrase it retires. A line holding the words apart is other wording, which a reader's search by wording reads for the old fact |

A tactical fix made outside a round's Causes reaches every place its defect stands, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) has it. So the builder fixes each place the exact wording stands, and reads each place marked `words apart` for the defect itself.
