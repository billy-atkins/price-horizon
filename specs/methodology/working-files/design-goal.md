## Design Goal

A design's goals ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) are agreed on before its design frame, and changed and weighed, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has them. Name a goal and refer to it in fields as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#names-within-a-design) has it. Prose refers to a goal as it refers to any record, by its record section and its Name ([`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference)).

The Name and Description each state the change the user needs. Test both fields for freedom of means under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame). Distinguish the user's own directive from agreement to the builder's proposal ([`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type)). An outcome already achieved in full wherever Spec of Record governs states no change. An outcome achieved only in part still states a change. So does an outcome the canon already requires and the work does not yet deliver.

A design goal is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)). A design's goals sit in its record section of that type:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Goals \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | a slug naming the required result, in kebab-case as a design document's Name is ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)) |
| Description | false | true | | text | the outcome the Purpose requires of this goal, written as this section has a goal written |

### Check Reference

[`specs/methodology/rule-checks/design-goal.md § Design Goal`](/specs/methodology/rule-checks/design-goal.md#design-goal)
