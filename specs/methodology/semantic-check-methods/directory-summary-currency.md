## Directory Summary Currency

The architecture addition compares a directory's `architecture.md` with the files it describes. [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) gives the two summaries different purposes.

**Who is handed what.** [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives an audit's reader the pairs of this check. For a reader over a design's work, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-unit) gives the pairs the reader owes. What each reader judges is as [`§ Directory Summary Currency § What the Reader Judges`](#what-the-reader-judges) decides.

**The source beside each clause.** The reader compares each clause with its source open, as [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) has it. The reader reads for each fault that [`specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source`](/specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md#how-a-summary-distorts-its-source) names.

**What is easy to miss.** The finding most often missed in an overview is something left out: a fact the detail files establish that a reader of the overview alone would never learn. [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) has an overview written to stand alone. See example [`§ Directory Summary Currency § Example of accepting an incomplete overview`](#example-of-accepting-an-incomplete-overview). The test is: would a reader of this file alone get a false picture, or be unable to follow a later section?

**Known limits.** A gap in an overview that shows only across several files, a fact no one file establishes alone, is not seen by a reader holding one file.

### What the Reader Judges

For an architecture reading, judge the overview against the file in the assigned pair. The [`specs/methodology/semantic-check-methods/index-descriptions.md § Index Descriptions`](/specs/methodology/semantic-check-methods/index-descriptions.md#index-descriptions) reading has its own pairs.

For a design's work, compare the overview or index row with the file on the other side of the pair. Read around them as far as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) requires.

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
