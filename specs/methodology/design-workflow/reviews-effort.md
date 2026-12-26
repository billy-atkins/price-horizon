## A Review's Effort

A review's reasoning effort is the level the user chose ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort)). At launch, use the controls available for the model and effort the user chose. If the agent cannot honor the choice, describe the limitation and available settings before starting.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Can the requested settings be supplied?, Has the user accepted the available settings?

| Can the requested settings be supplied? | Has the user accepted the available settings? | Launch |
|---|---|---|
| true | - | Start with the requested settings. |
| false | true | Start with the available settings the user accepted. |
| false | false | Await the user's decision. |

Record the launch settings as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) specifies. Tell the user that a review ran on the model, or at the effort, supplied at launch only where the agent shows the setting the review ran with.
