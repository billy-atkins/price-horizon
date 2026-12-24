## A Judgment Settled with a Round

A judgment the builder handed off, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A Handed-off Judgment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-handed-off-judgment) has one handed off, is settled with a review's round or on its own. A round takes its judgments once, as it is first settled. A judgment whose report does not identify it waits until the report is put right.

Where a judgment is settled is decided by its answers to the questions:
- **Research?** Whether its report is a report of research.
- **After the last round?** Whether it was handed off after the phase's last round.
- **Already recorded?** Whether an earlier judgment entry, or a review entry's Settled Judgments, holds its key.
- **Its report identifies it?** Whether its report's Design and Entry name this design and this judgment.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Research?, After the last round?, Already recorded?, Its report identifies it?

| Research? | After the last round? | Already recorded? | Its report identifies it? | Settled |
|---|---|---|---|---|
| - | - | true | - | already, and never again |
| true | - | false | - | on its own, as the builder takes in its Read Assessments |
| false | true | false | - | on its own, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § After the Last Round`](/specs/methodology/design-workflow/design-refactor-refine.md#after-the-last-round) has it settled |
| false | false | false | true | with the round |
| false | false | false | false | not yet: the design script refuses the round until the report's Design and Entry name this design and this judgment |

The log records each judgment's entry when [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) requires it.

**The Cause a judgment's Settlement cites.** Where the round holds Causes, each marked Settlement of a judgment settled with it cites its Cause, by the round's report and the Cause's key. Where the round holds none, the Settlement leaves its Cause out.

**An entered round checked again.** The round's judgments are the ones its entry's Settled Judgments names. Each key names a distinct report that a round could take when that round was settled. An entry written before the field existed names none, so which judgments its round took is not known. A primary Changed Place of such a round may name, in its Settles ([`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place)), a finding the round's own report does not hold. That alone is no failure, since the finding may be one of a judgment the round took.
