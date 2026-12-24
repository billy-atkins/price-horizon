## Agent Agnostic

This check reads the instructions for anything that assumes one particular agent.

**The candidates, then what it is given in full.** Where a candidate list comes with the check, the reader takes it as a guide. The reader then reads in full what it is given, as [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) has a candidate list used. The reader puts the test of [`specs/methodology/scope/agent-agnostic.md § Agent Agnostic`](/specs/methodology/scope/agent-agnostic.md#agent-agnostic) to each instruction.

**The usual candidates that are no finding.** Two things written for one tool are no finding: an opt-in helper, and an agent's project-local discovery settings. [`specs/methodology/scope/agent-agnostic.md § Agent Agnostic`](/specs/methodology/scope/agent-agnostic.md#agent-agnostic) excepts each, on the terms it states. The reader holds each candidate to those terms. See example [`§ Agent Agnostic § Example of checking an opt-in helper`](#example-of-checking-an-opt-in-helper).

### Example of checking an opt-in helper

#### Example Introductions

**Records:**
  - **Name:** checking-an-opt-in-helper \
    **Purpose:** Example to follow \
    **Expected Behavior:** Clear a helper that meets the exception's terms, by those terms.

#### Specimen

A project keeps an opt-in helper outside the methodology's scope. The helper is named for the one tool it serves. It points that tool at the project's skills and states no rule of its own. This use satisfies the exception.
