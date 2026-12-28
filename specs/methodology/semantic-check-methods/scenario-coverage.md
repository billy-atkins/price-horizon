## Scenario Coverage

This check reads a product file's test scenarios against the prose they test.

**The sections with no block first.** The reader first finds each capability section that has no `Test Scenarios` block at all. Reading the blocks cannot find a section that has none.

**Each block against its prose, both ways.** Look for a promise or guardrail with no scenario and for a scenario that goes beyond the prose. Check which side needs correcting under [`specs/methodology/acceptance-scenarios.md § Deciding What to Write`](/specs/methodology/acceptance-scenarios.md#deciding-what-to-write). An unsupported example cannot justify a new promise.

**Can the case occur?** For a claim about current behavior, follow the evidence under [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units). Check the concrete starting state and values, whether the actor can attempt the action, and the outcome the active settings and reachable path produce. Check failure and partial effects too. Distinguish a mistaken example from an unmet requirement.

Where intent is in doubt, follow the governing claim to its record under [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question). Check the basis for the provisional answer. Flag a scenario that treats that answer as agreed or implies that a proposed change is already in effect. Check coverage of the claims that stand independently.
