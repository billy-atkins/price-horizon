## Search

A search the builder or a reviewer ran for its own check, or a cold agent ran doing research, its records in a report's Searches:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Searches \
**Reference Key:** Search

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Search | true | true | | text | its key, its reviewer's file's name before it where a reviewer ran it |
| For | false | true | | text | the fact whose home it sought, the defect whose every place it found, or what the research it serves sought: a rule's reach, the frame's sweep or what restates a change |
| Navigation | false | false | false | "true", "false" | true only for a lookup used solely to locate text during research |
| Goals | false | true | | text | a list, each item the Name of a design goal ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)) the search serves, so a change at the goals finds the searches it reaches; or `none` alone, where Navigation is true or the Search was made for a check, a finding or a defect naming no goal of the design |
| Kind | false | true | | "citers", "cited sections", "lines", "terms", "code structure", "meaning", "pattern" | the kind of search made, a Kind of a search's result, whose form [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) states |
| Query | false | true | | text | what was asked, as it was given the search: a citation, a term, a structure with its name, a passage, or, where the Kind is "pattern", a regular expression |
| Exact | false | false | false | "true", "false" | of a Search of the Kind "terms", whether the search was asked for exact, as its result states it, so a run of the Search asks the same, each kind of search asking as [`§ Search § Who Asks for Exact`](#who-asks-for-exact) has it |
| Target | false | false | "current-operative-files" | "current-operative-files", "committed-operative-files", "current-fixture-files", "committed-fixture-files", "working-files" | the target the search was run with, one target to a Search, which a run of the Search reads; a Search logged under an earlier name of a target holds that name, read as the table of earlier names beside this type gives it and measured against the files that target reads as they then stand |
| Commit | false | false | none | text | the Commit the search's result holds, which a result holds only where its asker named a commit to the search, by its full name; a run of the Search reads that commit, and the last commit as it stands at the run where a Search of "committed-operative-files" or of "committed-fixture-files" holds none |
| Narrowed To | false | where the Target is "working-files" | | text | a list, the paths the search was narrowed to, which a search of the working files always names; a Search a tactical fix names holds no path of the operative files or of the fixture files |
| Requested Window | false | for a research search by meaning | | text | the requested first position and maximum count, both positive integers, written as `start 1 count 40` even for an empty result |
| Ranking Part | false | where the Kind is "meaning" | | text | the part of the ranking read, by the numbers its places hold in the ranking, as `1 to 40`; `none` where the ranking held no place there, the Places then `none` |
| Snapshot | false | true | | text | the snapshot code the search's result carried, in the form a search's result writes one, which [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) states, standing for the files of its Target as the search was made, so Searches holding one code were made against the same files |
| Places | false | true | | text | the places the search gave, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written, `none` where it gave none; where the Kind is "meaning", no more places than its Ranking Part spans |

The Required column is asked of a Search written in this form. A Search of a report logged before the form stood is read under the field names it was written with, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has a logged report read, so nothing the column requires is asked of it.

A Search logged before a target took its present name holds the name it was logged with, read as the target this table gives:

**Reference Key:** Earlier Name \
**Required:** Read As

| Earlier Name | Read As |
|---|---|
| "current-durable-files" | "current-operative-files" |
| "committed-durable-files" | "committed-operative-files" |

The design script reads the earlier names from this table, so no code holds one.

A search made in a design's work asks a target of the files as they stand, "current-operative-files" or "current-fixture-files", for the files the design works from. It asks a target of a commit's files, "committed-operative-files" or "committed-fixture-files", for the files before a design's work, naming a commit only to ask of that one commit. A search naming no target reads the operative files, and the fixture files are read only by a search asking for them, as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) has a fixture file read. While a design's uncommitted changes are kept, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has a send-back keep them, each search of the operative files or of the fixture files made for that design asks the target of a commit's files and names no commit, since the files as they stand then hold an apply's unfinished writing. A Search's Target is the target its search was run with, and its Commit the one its asker named. Which target is asked rests with whoever makes the search: no check holds a recorder to it, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search) has it.

Each Search names in its Goals the goals of the design it serves, each the Name of a goal the design holds: the goals the research it serves was made for, or the goals of the part of the design its check or its tactical fix bears on. A Search serving no goal of the design holds `none` alone, and only these may: a research lookup with Navigation true, a reviewer's Search, its key opening with its Reviewer Reading's key and a hyphen, made for a check or a finding that rests on a rule alone; a Search in the report of an audit's triage, made for a defect the design did not cause; and a Search a tactical fix's Proposed Change names, where each Finding its Cause settles names no goal in its Affected Goals. Whether a reviewer's or a triage's Search serves no goal rests on its recorder's word. A Search holding `none` counts toward no goal's Searches. In research, Navigation is true exactly when Goals holds `none`. A lookup supporting a conclusion or a coverage claim must instead name its goals and account for its matches. The requested window controls replay. The returned positions must lie within it.

### Who Asks for Exact

Whether a search by terms asks for exact is decided by its purpose, as this table has each kind of search ask:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Search \
**Annotations:** Why \
**Input Values:**
  - Search: "research's", "the builder's, a reviewer's or another cold agent's own, for its check", "a reader's search by wording for replaced wording", "a round's tactical fix's", "a tactical fix's made outside a round's Causes", "`--check-retired-wording`", "`--show-reach`"

| Search | Asks for exact | Why |
|---|---|---|
| "research's" | false | research asks where the files say something, a sentence with words between can say it, and a place research leaves out is an area no one assessed |
| "the builder's, a reviewer's or another cold agent's own, for its check" | false | it looks for where a fact already stands, to find its home or a second statement of it, so it needs every way the fact is worded |
| "a reader's search by wording for replaced wording" | false | it looks for each passage still stating the old fact, and a passage holding the phrase's words apart can still state it |
| "a round's tactical fix's" | true | the fix starts from a known defect in wording, and its Searches prove it reached every place the defect's exact wording stands. A sentence holding the words apart is other wording that may still use the term, as "the operative and fixture files" uses "operative files". The builder reads such a use for the defect itself, and the Searches hold only the exact wording |
| "a tactical fix's made outside a round's Causes" | false | the fix names no Search and no check holds it to one, so a search the builder makes for it is its own, finding every place the wording stands, together and apart; the builder fixes each place the exact wording stands and reads each place marked words apart for the defect itself |
| "`--check-retired-wording`" | true | asked in the design script's code, it proves a retired phrase's exact wording no longer stands; words standing apart are other wording, which a reader's search by wording reads for the old fact |
| "`--show-reach`" | true | asked in the design script's code, it lists the lines a change must rewrite because they hold the exact wording of the phrase it retires; a line holding the words apart is other wording, which a reader's search by wording reads for the old fact |
