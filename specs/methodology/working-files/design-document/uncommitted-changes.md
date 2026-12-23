## Uncommitted Changes

What becomes of each uncommitted change in a design's project, at each event of the design's work, by what the change is, sorted by its answers to the questions:
- **Written by the builder?** Whether the builder wrote the change, in this apply or in one a send-back kept.
- **Reached by a step?** Whether a step of the plan as it now stands reaches it, the change lying within the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)).
- **Logged?** Whether a `direct-edit` or a `user-edit` entry names it ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)).

So the steps' writing, a logged direct edit and a logged user's edit are the design's changes, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them. The builder's writing that no step reaches and no entry logs is none of them. At the writing state, the builder removes it, so none of it is left at the commit. A change the builder did not write that no entry logs is confirmed with the user, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart`](/specs/methodology/working-files/steering-decision.md#telling-a-steer-apart) has an edit of the user's confirmed:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Written by the builder?, Reached by a step?, Logged?, Event \
**Input Values:**
  - Event: "a send-back", "entering applying", "the writing", "the commit", "an abandonment"

| Written by the builder? | Reached by a step? | Logged? | Event | What Becomes Of It |
|---|---|---|---|---|
| true | - | - | "a send-back" | kept in place |
| false | - | true | "a send-back" | kept in place |
| false | - | false | "a send-back", "the writing", "the commit" | confirmed with the user |
| true | - | - | "entering applying" | admitted |
| false | - | true | "entering applying" | admitted |
| false | - | false | "entering applying" | refused, the design held in approved |
| - | - | true | "the writing" | kept |
| true | true | false | "the writing" | kept |
| true | false | false | "the writing" | removed |
| - | - | true | "the commit" | committed in the design's commit |
| true | true | false | "the commit" | committed in the design's commit |
| true | false | false | "the commit" | left out of the commit |
| true | - | - | "an abandonment" | reverted |
| false | - | true | "an abandonment" | reverted or kept, as the user chooses |
| false | - | false | "an abandonment" | left as it stands |
