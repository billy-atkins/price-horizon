## Design Goal

A design's goals ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) are agreed on before its design frame, and changed and weighed, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has them. A goal is named, never numbered, so a record speaks of a goal by its Name however the list changes. A design's goals, the cases of its frame's Scope and the principles of its Approach, its Frame Outcomes, steps and step Objectives each take a Name no other part of the design takes. A field naming any of them holds each by its Name alone, a list, one Name to an item, and the design script resolves each in the version its writer read. A report's references to a goal or step Objective follow [`§ Design Goal § Name Binding`](#name-binding). Prose cites a goal as a record is cited, by its record section and its Name ([`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation)).

A goal states the change the user needs and admits any means that delivers it within the user's constraints. A tool or method can belong in a goal when replacing it would deprive the user of something they require, as a directive of theirs states it; an agreement takes up the builder's framing and requires nothing ([`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type)). For a tool that can lead a reviewer to the correct source lines with either order of range endpoints, reaching those lines is the outcome. When the user needs to choose who installs prerequisites, an installation that eliminates the choice fails the goal. An outcome already achieved in full wherever Spec of Record governs states no change. An outcome achieved only in part, including one that the canon requires but the work does not deliver, still states a change.

A design's goals sit in its record section of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Goals \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the goal's slug, in kebab-case as a design document's Name is ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)), by which a field names it and prose cites it |
| Description | false | true | | text | what the goal asks of the change: an outcome removing a root cause of the harm the Problem states, written as this section has a goal written |

### Semantic Checks

**Records:**
  - **Name:** goal-states-an-outcome \
    **Tests:** each goal states the result the user needs across ways to deliver it, with a particular means required only where replacing it would lose a user requirement, as this section has a goal written \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per goal

  - **Name:** goal-states-a-change \
    **Tests:** each goal's outcome is a change, something new, updated or removed, and fails where its outcome already holds in full wherever Spec of Record governs, as this section has a goal state a change \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per goal

### Name Binding

A goal or step Objective keeps its identity when its name changes. The design records the original binding and each subsequent change in the same revision as the rename or retirement. The builder updates references within the current plan to the current spelling. A report keeps the spelling and version it recorded. An unchanged name needs no history until it is renamed, retired or reused.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Name Bindings \
**Reference Key:** Binding

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Binding | true | true | | text | a unique slug identifying this binding |
| Record | false | true | | text | a stable slug for one record within its major version, kept across its bindings |
| Kind | false | true | | "goal", "objective" | the kind of record named |
| From | false | true | | text | the first design version at which this binding holds |
| Name | false | while the record is active | | text | the spelling effective from that version. Omission retires the record |

Read the most recent binding in effect at the report's version. Its identity leads to the current name, or to the record as retired. A new record using an earlier spelling has its own identity and start version. One spelling identifies at most one record at a time. Two bindings for one record at the same version, a binding after retirement, or an unverified earlier identity cannot establish a reference. Where existing reports predate the history, record an original binding only for the interval the design's surviving evidence establishes. Bring an unresolved identity to the builder with the reference that needs it.
