## Directory Summary Currency

This check reads a directory's summaries, its `index.md` and its `architecture.md`, against the files they summarize.

**Two summaries, read apart.** An `index.md` and an `architecture.md` cover different ground, as [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) gives each altitude. So the reader checks each on its own, a pair at a time: one summary and one file it covers.

**Who is handed what.** [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives an audit's reader the pairs of this check. In a targeted audit, a part of a file the change wrote may stand in the whole file's place, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has it. For a reader over a design's work, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-unit) gives the pairs the reader owes. What each reader judges is as [`§ Directory Summary Currency § What the Reader Judges`](#what-the-reader-judges) decides.

**The source beside each clause.** The reader compares each clause with its source open, as [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) has it. The reader reads for each fault that [`specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source`](/specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md#how-a-summary-distorts-its-source) names.

**What is easy to miss.** The finding most often missed in an overview is something left out: a fact the detail files establish that a reader of the overview alone would never learn. [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) has an overview written to stand alone. See example [`§ Directory Summary Currency § Example of accepting an incomplete overview`](#example-of-accepting-an-incomplete-overview). The test is: would a reader of this file alone get a false picture, or be unable to follow a later section?

**Known limits.** A gap in an overview that shows only across several files, a fact no one file establishes alone, is not seen by a reader holding one file.

### What the Reader Judges

What a reader judges of a pair is decided by the work the reader reads for and by what the pair holds.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Read for, The pair \
**Input Values:**
  - Read for: "an audit", "a design's work"
  - The pair: "a whole file with its row or an overview", "a changed part of a file with its row or an overview", "a section of an overview with a place saying the same"

| Read for | The pair | The Reader Judges |
|---|---|---|
| "an audit" | "a whole file with its row or an overview" | that pair alone. The reader does not read every file the summaries cover |
| "an audit" | "a changed part of a file with its row or an overview" | only whether what that part now says leaves the row or the overview wrong. The reader does not judge whether they cover the rest of the file |
| "an audit" | "a section of an overview with a place saying the same" | that pair |
| "a design's work" | - | the overview or the row of the pair, against the file on the pair's other side. The reader reads around them as far as the reach [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) gives |

### Example of accepting an incomplete overview

#### Example Introductions

**Records:**
  - **Name:** accepting-an-incomplete-overview \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Read the overview as a standalone account. \
    **Warning Sign:** The detail file contains the fact but the overview omits it. \
    **Consequence:** Someone reading the overview alone forms an incomplete picture.

#### Specimen

The reviewer asks only "is it stated somewhere else?" and accepts an overview that omits a material fact.
