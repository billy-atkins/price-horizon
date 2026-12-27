## A Review's Effort

A review's reasoning effort is the level the user chose ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort)). At launch, use the controls available for the model and effort the user chose. If the agent cannot honor the choice, describe the limitation and available settings before starting.

The settings a review launches with are decided by whether the agent can supply the ones the user requested. Where it cannot, they are decided by whether the user accepted the ones available:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Can the requested settings be supplied?, Has the user accepted the available settings?

| Can the requested settings be supplied? | Has the user accepted the available settings? | Launches With |
|---|---|---|
| true | - | the requested settings |
| false | true | the available settings |
| false | false | no settings yet |

A review with no settings yet waits for the user's decision before it launches. Record the launch settings as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) specifies. Tell the user that a review ran on the model, or at the effort, supplied at launch only where the agent shows the setting the review ran with.
