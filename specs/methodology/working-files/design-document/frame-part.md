## Frame Part

A Frame Part is a named part of a design frame: a case of its Scope, a principle of its Approach or one of its Frame Outcomes. Each names the goals it rests on in its record, never inside its sentences. A change to a goal then finds each part to evaluate again, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](/specs/methodology/design-workflow/design-refactor-refine.md#the-order-of-a-designs-parts) has a change rebuild whatever names what it changed. A part states what the design changes. It cites the canon's home for each rule it relies on and leaves as it is, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has the design cite it.

Each kind of part is a record type of its own, extending this one with the Description its kind holds. A field naming a part of one kind, such as a step Objective's Upholds Frame Outcomes, therefore takes no part of another. This type holds no records of its own:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Frame Parts \
**Modifier:** Abstract \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | a slug naming the situation, constraint or required property without choosing a means, in kebab-case as a design document's Name is ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)), by which a field names it |
| Goals | false | true | | text | the goals it rests on, a list, one goal's Name to an item, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#names-within-a-design) has a field name a goal |

A frame part leaves to the steps every way of delivering the result within the user's constraints. When two ways differ, ask what the user would lose by choosing either. Where both deliver the promised result, the operational choice belongs in the steps. Where one loses a required result or constraint, the frame identifies that difference.

### Check Reference

[`specs/methodology/rule-checks/frame-part.md § Frame Part`](/specs/methodology/rule-checks/frame-part.md#frame-part)

## Scope Case

A case the change governs, one of the cases of a design frame's Scope ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Its records sit in the Cases field of the frame's Scope ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Extends:** `§ Frame Part` \
**Plural Name:** Scope Cases

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Description | false | true | | text | a situation distinguished by the result the user needs or the constraint it must satisfy |

## Approach Principle

A principle the solution applies, one of the principles of a design frame's Approach ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Its records sit in the Approach's Principles field ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Extends:** `§ Frame Part` \
**Plural Name:** Approach Principles

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Description | false | true | | text | a constraint on admissible solutions and what it protects |

## Frame Outcome

An observable property the applied work must have, one of the Frame Outcomes of a design frame ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The property holds wherever the goals and Scope require it, including relevant cases first encountered while working out the steps. The reviewer judges it against the steps before the apply and against the applied work afterward. The outcome names its goals as [`§ Frame Part`](#frame-part) requires. The step Objectives that uphold it name it as [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective) requires.

A design's Frame Outcomes sit in its frame's record section of this type ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Extends:** `§ Frame Part` \
**Plural Name:** Frame Outcomes

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Description | false | true | | text | the observable property the applied work must have and how a reader can judge it |

### Check Reference

[`specs/methodology/rule-checks/frame-outcome.md § Frame Outcome`](/specs/methodology/rule-checks/frame-outcome.md#frame-outcome)
