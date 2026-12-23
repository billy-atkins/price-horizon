## Directory Summary Currency

This check reads a directory's summaries, its `index.md` and its `architecture.md`, against the files they summarize.

**Two summaries, read apart.** An `index.md` and an `architecture.md` cover different ground, as [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) gives each altitude. So the reader checks each on its own. In an audit, the reader reads, once, every file the summaries cover, then checks the overview against all of them and each `index.md` row against its own file. Over a design's work, a self-review, a pass or the post-apply review, the reader owes the pairs [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-unit) gives a comparing reading, and checks the overview or the row of each against the file on its other side, reading around them as far as the reach [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) gives.

**The source beside each clause.** The reader compares each clause with its source open, as [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) has it. The reader reads for each fault that [`specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source`](/specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md#how-a-summary-distorts-its-source) names.

**What is easy to miss.** The finding most often missed in an overview is something left out: a fact the detail files establish that a reader of the overview alone would never learn. [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) has an overview written to stand alone. See example [`§ Directory Summary Currency § Example of accepting an incomplete overview`](#example-of-accepting-an-incomplete-overview). The test is: would a reader of this file alone get a false picture, or be unable to follow a later section?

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
