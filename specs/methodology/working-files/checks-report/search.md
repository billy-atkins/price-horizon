## Search

A Search records one search made through [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope). The builder or a reviewer made it for a check of its own, or a cold agent made it doing research. The records sit in a report's Searches:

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
| Query | false | true | | text | what was asked, as it was given the search: a citation, a term, a structure with its name, a passage, or, for a search by pattern, a regular expression |
| Exact | false | false | false | "true", "false" | of a search by terms, whether it was asked for exact, as its result states it. [`§ Search § Who Asks for Exact`](#who-asks-for-exact) decides what each search asks |
| Target | false | false | "current-operative-files" | [`§ Search § Search Targets`](#search-targets) | the target the search was run with, one target to a Search. A Search logged under an earlier name of a target holds that name, and [`§ Search § Earlier Names of a Target`](#earlier-names-of-a-target) says which target it is read as |
| Commit | false | false | none | text | the commit its asker named to the search, by its full name, as the search's result holds it |
| Narrowed To | false | where the Target is "working-files" | | text | a list, the paths the search was narrowed to. A search of the working files always names them. A Search a tactical fix names holds no path of the operative files or of the fixture files |
| Requested Window | false | for a research search by meaning | | text | the requested first position and maximum count, both positive integers, written as `start 1 count 40` even for an empty result. The positions the search returned lie within it |
| Ranking Part | false | where the Kind is "meaning" | | text | the part of the ranking read, by the numbers its places hold in the ranking, as `1 to 40`. It is `none` where the ranking held no place there, and the Places are then `none` too |
| Snapshot | false | true | | text | the snapshot code the search's result carried, in the form [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) gives one. It stands for the files of the Target as the search was made, so Searches holding one code were made against the same files |
| Places | false | true | | text | the places the search gave, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written, `none` where it gave none. A search by meaning gives no more places than its Ranking Part spans |

How a run of a recorded Search reads its files is as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search) has it.

The Required column is asked of a Search written in this form. A Search of a report logged before the form stood is read under the field names it was written with, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § A Logged Report`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#a-logged-report) has a logged report read. So nothing the column requires is asked of it.

### Kinds of Search

Each kind of search, held by a Search. [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) says what each finds and gives the form of its result:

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

Each target a search answers over, held by a Search:

**Reference Key:** Search Target \
**Required:** Files

| Search Target | Files |
|---|---|
| current-operative-files | the operative files as they stand |
| committed-operative-files | the operative files as a commit holds them |
| current-fixture-files | the fixture files as they stand |
| committed-fixture-files | the fixture files as a commit holds them |
| working-files | the working files the search is narrowed to |

### Earlier Names of a Target

A Search logged before a target took its present name is read as a Search of the target its earlier name is read as. The design script reads the earlier names from the canon, so no code holds one:

**Reference Key:** Earlier Name \
**Required:** Read As

| Earlier Name | Read As |
|---|---|
| "current-durable-files" | "current-operative-files" |
| "committed-durable-files" | "committed-operative-files" |

### Which Target a Search Asks

A search naming no target reads the operative files. A search reads the fixture files only by asking for them, as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) has a fixture file read. A search of the working files asks for the working files by name.

Which target a search of the operative files or the fixture files asks, made in a design's work, is decided by its answers to the questions:
- **The design's changes kept?** Whether the design's uncommitted changes are kept, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has a send-back keep them.
- **Asked for.** Which files the search is for: the files the design works from, the files before the design's work, or the files of one commit.
- **Files.** Whether it asks for the operative files or the fixture files.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The design's changes kept?, Asked for, Files \
**Annotations:** Why \
**Input Values:**
  - Asked for: "the files the design works from", "the files before the design's work", "the files of one commit"
  - Files: "the operative files", "the fixture files"

| The design's changes kept? | Asked for | Files | Target | Names a commit? | Why |
|---|---|---|---|---|---|
| true | - | "the operative files" | committed-operative-files | false | the files as they stand hold an apply's unfinished writing |
| true | - | "the fixture files" | committed-fixture-files | false | the files as they stand hold an apply's unfinished writing |
| false | "the files the design works from" | "the operative files" | current-operative-files | false | |
| false | "the files the design works from" | "the fixture files" | current-fixture-files | false | |
| false | "the files before the design's work" | "the operative files" | committed-operative-files | false | |
| false | "the files before the design's work" | "the fixture files" | committed-fixture-files | false | |
| false | "the files of one commit" | "the operative files" | committed-operative-files | true | |
| false | "the files of one commit" | "the fixture files" | committed-fixture-files | true | |

Which target is asked rests with whoever makes the search. [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search) says what a check reads of it.

### When Goals Holds None

A Search names the goals of the design it serves, so a change at the goals finds the searches it reaches. A Search of research names the goals the research was made for. Any other Search names the goals of the part of the design that its check or its tactical fix bears on. A Search holding `none` counts toward no goal's Searches.

Which Searches hold `none` is decided by what the Search was made for. Whether a reviewer's or a triage's Search serves no goal rests on its recorder's word:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Made for \
**Input Values:**
  - Made for: "navigation in research", "a conclusion or a coverage claim of research", "a reviewer's check or finding resting on a rule alone", "a defect an audit's triage holds and the design did not cause", "a tactical fix each of whose Cause's Findings names no goal in its Affected Goals", "anything else"

| Made for | Goals |
|---|---|
| "navigation in research" | `none` alone, and Navigation is true |
| "a conclusion or a coverage claim of research" | the goals it serves, and the research accounts for its matches |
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
  - Search: "research's", "the builder's, a reviewer's or another cold agent's own, for its check", "a reader's search by wording for replaced wording", "a round's tactical fix's", "a tactical fix's made outside a round's Causes", "`--check-retired-wording`", "`--show-reach`"

| Search | Asks for exact | Why |
|---|---|---|
| "research's" | false | research asks where the files say something, and a sentence with words between can say it. A place research leaves out is an area no one assessed |
| "the builder's, a reviewer's or another cold agent's own, for its check" | false | it looks for where a fact already stands, to find its home or a second statement of it, so it needs every way the fact is worded |
| "a reader's search by wording for replaced wording" | false | it looks for each passage still stating the old fact, and a passage holding the phrase's words apart can still state it |
| "a round's tactical fix's" | true | the fix starts from a known defect in wording, and its Searches prove it reached every place the defect's exact wording stands. A sentence holding the words apart is other wording that may still use the term, as "the operative and fixture files" uses "operative files". The builder reads such a use for the defect itself, and the Searches hold only the exact wording |
| "a tactical fix's made outside a round's Causes" | false | the fix names no Search and no check holds it to one. So a search the builder makes for it is its own, and finds every place the wording stands, together and apart |
| "`--check-retired-wording`" | true | asked in the design script's code, it proves a retired phrase's exact wording no longer stands. Words standing apart are other wording, which a reader's search by wording reads for the old fact |
| "`--show-reach`" | true | asked in the design script's code, it lists the lines a change must rewrite because they hold the exact wording of the phrase it retires. A line holding the words apart is other wording, which a reader's search by wording reads for the old fact |

For a tactical fix made outside a round's Causes, the builder fixes each place the exact wording stands. It reads each place marked words apart for the defect itself.
