## Uncommitted Changes

What becomes of an uncommitted change in a design's project is decided by its answers to the questions:
- **Written by the builder?** Whether the builder wrote the change, in this apply or in one a send-back kept.
- **Reached by a step?** Whether a step of the plan as it now stands reaches it, the change lying within the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)).
- **Logged?** Whether a current `required-work` entry, an authorized `direct-edit` or a `user-edit` entry names it ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)). Include entries in the continuation.
- **Event.** The event of the design's work the change stands at. Under version control a design ends at the commit. In a project without it, a design ends without a commit.
- **Directed?** Whether explicit application is in force.

The user confirms a change as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart`](/specs/methodology/working-files/steering-decision.md#telling-a-steer-apart) has an edit of the user's confirmed. [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) says which changes are the design's.

Without version control, an uncommitted change is one made since the copy [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) describes was kept. So a design entering applying for the first time meets none. No change can be committed apart from the design's there. So from the design's first apply to its end, the project takes in no change made for another reason. An edit of the builder's that is unrelated to the design waits for that end. An edit the user confirms as intended is logged as the user's edit, and the design's checks read it with the design's changes. This limit is deliberate, since telling other work apart would take a store of changes, which is what version control is.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Directed?, Written by the builder?, Reached by a step?, Logged?, Event \
**Input Values:**
  - Event: "a send-back", "entering applying", "the writing", "the commit", "an end without a commit", "an abandonment"

| Directed? | Written by the builder? | Reached by a step? | Logged? | Event | What Becomes Of It |
|---|---|---|---|---|---|
| - | true | - | - | "a send-back" | kept in place |
| - | false | - | true | "a send-back" | kept in place |
| - | false | - | false | "a send-back", "the writing", "the commit", "an end without a commit" | confirmed with the user |
| - | true | - | - | "entering applying" | admitted |
| - | false | - | true | "entering applying" | admitted |
| true | false | - | false | "entering applying" | refused, retaining directed status |
| false | false | - | false | "entering applying" | refused, retaining approved status |
| - | - | - | true | "the writing" | kept |
| - | true | true | false | "the writing" | kept |
| - | true | false | false | "the writing" | removed |
| - | - | - | true | "the commit" | committed in the design's commit |
| - | true | true | false | "the commit" | committed in the design's commit |
| - | true | false | false | "the commit" | left out of the commit |
| - | - | - | true | "an end without a commit" | left in the project's files as the design's |
| - | true | true | false | "an end without a commit" | left in the project's files as the design's |
| - | true | false | false | "an end without a commit" | removed |
| - | true | - | - | "an abandonment" | reverted |
| - | false | - | true | "an abandonment" | reverted or kept, as the user chooses |
| - | false | - | false | "an abandonment" | left as it stands |
