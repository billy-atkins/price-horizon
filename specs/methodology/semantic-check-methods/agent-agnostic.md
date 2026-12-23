## Agent Agnostic

This check reads the instructions for anything that assumes one particular agent.

**The candidates, then what it is given in full.** Where a candidate list comes with the check, the reader takes it as a guide to each line that names a vendor, a model or a path only one tool uses. The reader then reads in full what it is given, as [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) has a candidate list used. The reader puts the test of [`specs/methodology/scope/agent-agnostic.md § Agent Agnostic`](/specs/methodology/scope/agent-agnostic.md#agent-agnostic) to each instruction.

**The usual candidate that is no finding.** See example [`§ Agent Agnostic § Example of checking an opt-in helper`](#example-of-checking-an-opt-in-helper).

### Example of checking an opt-in helper

#### Example Introductions

**Records:**
  - **Name:** checking-an-opt-in-helper \
    **Purpose:** Example to follow \
    **Expected Behavior:** Apply the exception for helpers explicitly named by the project.

#### Specimen

The root `AGENTS.md` names its opt-in helpers and the tools they serve. This use satisfies the exception.
