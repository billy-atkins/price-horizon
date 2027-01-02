## Cause

A Cause is what let one or more of a round's findings into the design, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](/specs/methodology/design-workflow/design-refactor-refine.md#the-round-at-its-causes) has a round settled at its causes. The round makes a Cause's Proposed Change once the round is settled.

**A change waiting on the user.** Before application the change waits for the user's call where the Cause settles a tertiary finding or its Proposed Change reaches a tertiary place, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has the builder stop. It is then made as the user decides. Each Settlement naming the Cause records that decision in its User Decision. Where the user hands the line on or cuts it off, the Proposed Change holds nothing that call leaves out.

**A Cause without a change.** [`§ Cause § When a Cause Holds a Proposed Change`](#when-a-cause-holds-a-proposed-change) decides which Causes hold none. Each Settlement naming such a Cause says why in its How Settled.

A round's Causes sit in its report's Causes:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Causes \
**Reference Key:** Cause

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Cause | true | true | | text | its key |
| Decision | false | true | | text | the name the builder gives the concept the findings it settles touch, kept across the phase's rounds |
| Continues | false | false | none | text | the earlier round's Cause it continues, by that round's report and the Cause's key, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Outcome | false | where Continues is held | | [`specs/methodology/working-files/checks-report/trace.md § Mechanism Outcomes`](/specs/methodology/working-files/checks-report/trace.md#mechanism-outcomes) | the outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives it |
| Conflicting Steers | false | false | none | text | each steer it presses on, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Weigh the Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#weigh-the-steers) has it weighed, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Misses | false | where [`§ Cause § When a Cause Holds Misses`](#when-a-cause-holds-misses) requires them | | a list of [`§ Miss`](#miss) | why the builder's pass and self-review let each flaw it settles through |
| Proposed Change | false | where [`§ Cause § When a Cause Holds a Proposed Change`](#when-a-cause-holds-a-proposed-change) requires one | | [`§ Proposed Change`](#proposed-change) | the change the round proposes at it |

### When a Cause Holds a Proposed Change

Whether a Cause holds a Proposed Change is decided by its answers to the questions:
- **Settles a flaw?** Whether it settles a design flaw or an implementation flaw.
- **Its nits fixed?** Whether the round fixes the nits it settles.
- **A finding outside the applied work?** Whether the round is a post-apply round, and a Settlement naming the Cause gives Lies In `the design plan` or `handed on`.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Settles a flaw?, Its nits fixed?, A finding outside the applied work?

| Settles a flaw? | Its nits fixed? | A finding outside the applied work? | Proposed Change |
|---|---|---|---|
| - | - | true | none |
| true | - | false | required |
| false | true | false | required |
| false | false | false | none |

### When a Cause Holds Misses

Whether a Cause holds Misses is decided by its answers to the questions:
- **A flaw names this Cause?** Whether a Settlement of a design flaw or an implementation flaw names this Cause. The Settlements read are the round's own and those of the judgments settled with the round ([`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round)).
- **Settled judgments known?** Whether it is known which judgments were settled with the round. It is known as the round is first settled, and on a recheck of an entry that holds Settled Judgments.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A flaw names this Cause?, Settled judgments known?

| A flaw names this Cause? | Settled judgments known? | Misses on this Cause |
|---|---|---|
| true | - | required |
| false | true | absent |
| false | false | optional |

## Miss

A Miss ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is recorded with its kind, one record to a miss. The records sit in a Cause's Misses:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Misses \
**Reference Key:** Miss

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Miss | true | true | | text | its key |
| Kind | false | true | | "place not read", "place read stale", "place read in part", "question not asked" | the miss's kind |
| Place | false | where its Kind is not `question not asked` | | text | the place missed, identifying the self-review record when the miss concerns a delivery it claimed, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Reads | false | where its Kind is not `question not asked` | | text | the places the builder then read for it, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Question | false | where its Kind is `question not asked` | | text | the question not asked, identifying the self-review record when the miss concerns a delivery it claimed |
| Answer | false | where its Kind is `question not asked` | | text | the answer the work gave the question, asked as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](/specs/methodology/design-workflow/design-refactor-refine.md#group) has it asked |

## Proposed Change

A Proposed Change is the change a round proposes at a cause. Its record sits in a Cause's Proposed Change:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Proposed Changes \
**Reference Key:** Kind

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Kind | true | true | | [`specs/methodology/working-files/checks-report/finding.md § Kinds of Fix`](/specs/methodology/working-files/checks-report/finding.md#kinds-of-fix) | the change's kind |
| Search | false | where its Kind is `tactical fix` | | text | the search that found every place its defect stands |
| Reason | false | where its Kind is `tactical fix` | | text | why its fix is a tactical one |
| Decision Rewritten | false | where its Kind is `design fix` or `step fix` | | text | the decision it rewrites whole |
| Places | false | true | | a list of [`§ Proposed Change § Changed Place`](#changed-place) | the places it changes |

### Changed Place

A Changed Place is one place changed by a change the builder makes. It holds the place's order and what the place descends from. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) orders it. Its records sit in a Proposed Change's Places and in a Settlement's Places:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Changed Places \
**Reference Key:** Place

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Place | true | true | | text | the place changed, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Order | false | true | | [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Orders`](/specs/methodology/working-files/checks-report/settlement.md#orders) | its order |
| Settles | false | where its Order is `primary` | | text | the findings whose fix it is, a list, one Finding's key to an item |
| Follows | false | where its Order is `secondary` or `tertiary` | | text | the place of the same change it follows, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written. A secondary place follows the primary place it aligns with. A tertiary place follows the secondary place whose change made it needed |
