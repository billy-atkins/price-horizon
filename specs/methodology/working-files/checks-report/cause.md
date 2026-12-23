## Cause

A cause of a round settled at its causes, its records in a report's Causes, each holding its Misses and its Proposed Change. A Cause's Proposed Change is the change the round proposes at it, made once the round is settled. Where the Cause settles a tertiary finding, or its Proposed Change reaches a tertiary place, the change waits for the user's call there, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has the builder stop. The change is then made as the user's decision has it, and each Settlement naming the Cause records that decision in its User Decision. Where the user's call hands the line on or cuts it off, the Proposed Change holds nothing the call leaves out.

A Cause holds no Proposed Change where its nits are left, or where a Settlement naming it places its findings in `the design plan` or `handed on`. Such a Cause says why in the How Settled of each Settlement naming it. A Cause continuing an earlier round's Cause cites that Cause by the round's report and the Cause's key. The citation is one place, written as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Causes \
**Reference Key:** Cause

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Cause | true | true | | text | its key |
| Decision | false | true | | text | the name the builder gives the concept the findings it settles touch, kept across the phase's rounds |
| Continues | false | false | none | text | the earlier round's cause it continues |
| Outcome | false | where Continues is held | | [`specs/methodology/working-files/checks-report/trace.md § Mechanism Outcomes`](/specs/methodology/working-files/checks-report/trace.md#mechanism-outcomes) | the outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives it |
| Conflicting Steers | false | false | none | text | each steer it presses on, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Weigh the Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#weigh-the-steers) has it weighed, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Misses | false | where it settles a design flaw or an implementation flaw | | a list of [`§ Miss`](#miss) | why the builder's pass and self-review let each flaw through, checked under [`§ Cause § When a Cause Holds Misses`](#when-a-cause-holds-misses) |
| Proposed Change | false | where it settles a flaw, no Settlement naming it giving Lies In the design plan or handed on in a post-apply round | | [`§ Proposed Change`](#proposed-change) | the change the round proposes at it, a Cause settling only nits holding one where the round fixes them |

### When a Cause Holds Misses

The Settlements available to check a Cause are the round's own and those of its selected judgments under [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round). Ownership is known at first settlement and on recheck of an entry with Settled Judgments. A flaw in this decision is a design flaw or an implementation flaw.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A flaw cites this Cause?, Ownership known?

| A flaw cites this Cause? | Ownership known? | Misses on this Cause |
|---|---|---|
| true | - | required |
| false | true | absent |
| false | false | optional |

## Miss

Why the builder's own pass and self-review let a flaw through, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines a miss, its records in a Cause's Misses:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Misses \
**Reference Key:** Miss

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Miss | true | true | | text | its key |
| Kind | false | true | | "place not read", "place read stale", "place read in part", "question not asked" | the miss's kind |
| Place | false | where its Kind is not `question not asked` | | text | the place missed, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Reads | false | where its Kind is not `question not asked` | | text | the places the builder then read for it, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Question | false | where its Kind is question not asked | | text | the question not asked |
| Answer | false | where its Kind is question not asked | | text | the answer the work gave the question, asked before the round's change was proposed |

## Proposed Change

The change a round proposes at a cause, its record in a Cause's Proposed Change. Each place it changes is ordered and traced as [`§ Proposed Change § Changed Place`](#changed-place) has it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Proposed Changes \
**Reference Key:** Kind

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Kind | true | true | | [`specs/methodology/working-files/checks-report/finding.md § Kinds of Fix`](/specs/methodology/working-files/checks-report/finding.md#kinds-of-fix) | the change's kind |
| Search | false | where its Kind is tactical fix | | text | the search that found every place its defect stands |
| Reason | false | where its Kind is tactical fix | | text | why its fix is a tactical one |
| Decision Rewritten | false | where its Kind is design fix or step fix | | text | the decision it rewrites whole |
| Places | false | true | | a list of [`§ Proposed Change § Changed Place`](#changed-place) | the places it changes |

### Changed Place

A place a change the builder makes changes, its records in a Proposed Change's Places and a Settlement's Places, ordered as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) orders a change's places:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Changed Places \
**Reference Key:** Place

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Place | true | true | | text | the place changed, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Order | false | true | | [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Orders`](/specs/methodology/working-files/checks-report/settlement.md#orders) | its order |
| Settles | false | where its Order is primary | | text | the findings whose fix it is, a list, one Finding's key to an item |
| Follows | false | where its Order is secondary or tertiary | | text | the place of the same change it follows, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written: a secondary place's the primary place it aligns with, and a tertiary place's the secondary place whose change made it needed |
