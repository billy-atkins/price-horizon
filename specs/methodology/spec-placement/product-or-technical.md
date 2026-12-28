## Product or Technical

**Reference Key:** Spec \
**Required:** Covers

| Spec | Covers |
|---|---|
| Product | The capabilities and guarantees people and external systems can rely on, including what operators can do, what a buyer can expect of roles and access, and the contracts callers and other recipients can depend on. |
| Technical | How those results are achieved, including algorithms, schemas, service boundaries, models and infrastructure. |

**The test.** Who can rely on this result, under what conditions, and what would have to stay true for them if the mechanism changed? Ask separately for each person and external system. A system that receives an event can rely on a result even if it never calls the application.

Account for each distinct result. Include failures, limits, partial effects and the absence of an expected effect. An operator deciding whether to retry may need to know which changes survived a failure. A product section describing only how to start the operation leaves that result uncovered.

State the result as a product capability or guarantee, however familiar. Include a term where a user needs its meaning to trust what the product shows. A field an API consumer needs to interpret a result can belong to the contract. An incidental detail of its encoding stays technical. Visibility alone establishes no guarantee.

**Two drawings of one building.** A product spec is the architect's drawing and a technical spec is the structural engineer's. The architect draws what the building is and everything the people in it will experience. The engineer draws how it can be built and keep working for them. Both drawings are of the same building, drawn twice for two purposes. Neither summarizes the other.

This is why a product spec states facts that sound like infrastructure. The architect draws a wall rated to hold back fire for two hours, because someone occupying the building relies on that. The engineer states the assembly that achieves the rating. See example [`§ Product or Technical § Example of placing an encryption commitment`](#example-of-placing-an-encryption-commitment).

The two drawings also divide the building differently. An architect organizes by room and an engineer by structural system. The sheets do not correspond one to one. Finding which beam carries which room takes a drawing made for that purpose. The specs are the same. Product and technical specs do not decompose alike. The usual way to keep them in view at once is a traceability table tying each product-facing capability to the mechanism producing it.

**When a fact needs both.** State the plain form in the product spec. Explain the mechanism in the technical spec to the extent it is known. Connect the two under [`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability).

**Existing behavior.** State what the application actually does under the conditions described. Assess each claim under [`§ Product or Technical § Evidence for Existing Behavior`](#evidence-for-existing-behavior).

**A construct's rendering on each side.** A construct modeling one fact may render differently on each side. Neither rendering is the other at a finer level of detail. How each construct renders:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Construct \
**Annotations:** Why

| Construct | Product spec | Technical spec | Why |
|---|---|---|---|
| "DAG", "State Machine for a process" | a business-readable table of its steps, decision points and outcomes | the DAG or State Machine that carries it out | |
| Constraint | the plain guarantee | its enforcement, what its Enforced By names | |
| "State Machine for an entity's or a system's status", "Decision Table" | the construct itself | the same construct | |
| Record Form of entries written repeatedly | the construct itself | the same construct | |
| "Record Form of a closed set", "Basic Table of a closed set" | the closed set: its type and its records, or its Basic Table | the data storing it, its database design and any enum naming its members, citing the set | |
| Basic Table sampling an open set | the sample, said to be one | the data holding the open set and how it grows, citing the sample | a reader then takes its rows as instances and never as the whole set |
| Basic Table holding a standalone script input | any result of the input that passes the reliance test | the input as the script reads it | |
| Algorithm | no rendering | the Algorithm | a business reader has no use for step-by-step computation |

**A promise that cannot be built.** Writing the technical spec tests a product promise against what is possible. A promise no mechanism can make true is amended in the product spec, as the user decides ([`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas)), rather than left standing.

### Evidence for Existing Behavior

A claim can describe how the application works, state an agreed requirement or express an intention for future work. Establish the claim's authority before changing it. Compare each claim with the evidence for the conditions it describes.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Authority of the claim, Evidence of delivery

| Authority of the claim | Evidence of delivery | Treatment |
|---|---|---|
| unclear | - | Establish what the text was meant to settle before replacing it. Keep the observed facts separate. |
| description | confirms | Retain the supported description. |
| description | contradicts | Correct the account to match the observed result. |
| agreed requirement | confirms | Preserve the requirement. The evidence also supports a claim of delivery under those conditions. |
| agreed requirement | contradicts | Preserve the requirement and identify the shortfall. |
| "description", "agreed requirement" | insufficient | Leave delivery unverified. An agreed requirement still stands. |
| future intention | - | Keep the intention with the planned work. Only independent evidence can establish current behavior. |

### Example of placing an encryption commitment

#### Example Introductions

**Records:**
  - **Name:** placing-an-encryption-commitment \
    **Purpose:** Example to follow \
    **Expected Behavior:** Put the buyer's guarantee in the product spec and the mechanism in the technical spec.

#### Specimen

The product spec promises encryption at rest. The technical spec identifies the keys and their rotation schedule.
