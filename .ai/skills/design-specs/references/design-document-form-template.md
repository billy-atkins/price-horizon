# Design Document

**Name:** {a slug (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)} \
**Version:** {this field only once the design script writes it: the version it works out from the log, left out at its default (`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`)} \
**Status:** {a state (`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`)} \
**Source:** {the user's words, quoted, or the finding (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)} \
**Scope:** {a scope a design may declare (`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`)} \
**Spawned By:** {a design document's Name, or none (`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`)} \
**Depends On Designs:** {design documents' Names, separated by semicolons, or none (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)} \
**Validated:** {none, until the design script writes the stamp (`specs/methodology/working-files/stamp.md § A Stamp`)}

## The Problem

{the problem (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)}

## Design Goals

{`Not yet stated.` until the user agrees on the goals, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it; then:}

**Records:**
  - **Name:** {a slug (`specs/methodology/working-files/design-goal.md § Design Goal`)} \
    **Description:** {what the goal asks (`specs/methodology/working-files/design-goal.md § Design Goal`)}

## Name Bindings

{this section only where `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it required; then the original binding and each later change:}

**Records:**
  - **Binding:** {a unique slug (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding`)} \
    **Record:** {the record's stable identity (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding`)} \
    **Kind:** {goal or objective (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding`)} \
    **From:** {the first version it holds in (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding`)} \
    **Name:** {the name's spelling, left out at retirement (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding`)}

## The Design Frame

### Scope

**Cases:**
  - **Name:** {a slug (`specs/methodology/working-files/design-document/frame-part.md § Frame Part`)} \
    **Goals:**
      - {a goal's Name, one to an item (`specs/methodology/working-files/design-document/frame-part.md § Frame Part`)}

    **Description:** {a case the change governs, and what tells it apart from the others (`specs/methodology/working-files/design-document/frame-part.md § Scope Case`)}

{the sweep's method (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)}

### Assessed Areas

**Records:**
  - **Area:** {a place (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`)} \
    **Impact:**
      - {an impact, one to an item (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`)}

    **Assessments:**
      - **Goal:** {current contributing goal (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Assessment Source`)} \
        **Reports:**
          - {original report cited as a place (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Assessment Source`)}

### Question Links

{Omit unless earlier questions carry into the agreed goals. (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward`)}

**Links:**
  - **Link:** {unique key (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Question Link`)} \
    **Earlier Major:** {original major version (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Question Link`)} \
    **Original Goal:** {goal at the original reading (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Question Link`)} \
    **Goal:** {current goal (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Question Link`)} \
    **Basis:** {which question remains, why and what it depends on (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Question Link`)}

### Approach

**Principles:**
  - **Name:** {a slug (`specs/methodology/working-files/design-document/frame-part.md § Frame Part`)} \
    **Goals:**
      - {a goal's Name, one to an item (`specs/methodology/working-files/design-document/frame-part.md § Frame Part`)}

    **Description:** {a principle the solution applies, one record to each (`specs/methodology/working-files/design-document/frame-part.md § Approach Principle`)}

### Frame Outcomes

**Records:**
  - **Name:** {a slug (`specs/methodology/working-files/design-document/frame-part.md § Frame Part`)} \
    **Goals:**
      - {a goal's Name, one to an item (`specs/methodology/working-files/design-document/frame-part.md § Frame Part`)}

    **Description:** {what the applied work achieves, and how that is judged (`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome`)}

## Steering Decisions

{this section only once the user has steered the design, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it}

**Records:**
  - **Name:** {a short name (`specs/methodology/working-files/steering-decision.md § Steering Decision`)} \
    **Prompted By:** {what prompted the steer (`specs/methodology/working-files/steering-decision.md § Steering Decision`)} \
    **Type:** {a steer's type (`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`)} \
    **Steer:** {the user's words, quoted (`specs/methodology/working-files/steering-decision.md § Steering Decision`)} \
    **Decision:** {the essence of what the steer decided (`specs/methodology/working-files/steering-decision.md § Steering Decision`)} \
    **Changes:**
      - {each part whose decision the steer changes, `Out of Scope item` where it approves an Out of Scope item as written, `application research` beside `the Assessed Areas` where it is the user's choice to research the application in a canon design, or `none` (`specs/methodology/working-files/steering-decision.md § Steering Decision`)}

## Design Plan Steps

{`Not yet drafted.` until drafting states the steps, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it; then:}

**Records:**
  - **Name:** {a slug (`specs/methodology/working-files/design-plan-step.md § Design Plan Step`)} \
    **What:** {where the step changes and creates: each place it changes, and each directory it creates under (`specs/methodology/working-files/design-plan-step.md § Design Plan Step`)} \
    **Why:** {why the step is needed (`specs/methodology/working-files/design-plan-step.md § Design Plan Step`)} \
    **Depends On Steps:** {none, or a list of steps' Names, one to an item (`specs/methodology/working-files/design-plan-step.md § Design Plan Step`)} \
    **Drafts:** {this field only where the step owes a Draft, as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place` has one owed. It holds a Draft for each place the step drafts (`specs/methodology/working-files/design-plan-step.md § Design Plan Step`).}
      - **Place:** {the one place the Draft stands for, by its full path, within its step's What, citing the files as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft` has a Place cite them} \
        **Operation:** {the keyed change, where required by `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`} \
        **Snippet:**

          ```{markdown, or the code's language}
          {omit the Snippet field and its block for a removal. For add or replace, give the one complete item. For a whole place or code, give its text or means under `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`.}
          ```

    **Objectives:**
      - **Name:** {a slug (`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`)} \
        **Goals:**
          - {a goal's Name, one to an item (`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`)}

        **Upholds Frame Outcomes:**
          - {a Frame Outcome's Name, one to an item (`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`)}

        **State:** {a state the applied work holds (`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`)}

## Retired Phrases

{this section only where the design retires wording, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it; then:}

**Records:**
  - **Phrase:** {a word or phrase (`specs/methodology/working-files/retired-phrase.md § Retired Phrase`)} \
    **Replacement:** {the wording used instead (`specs/methodology/working-files/retired-phrase.md § Retired Phrase`)} \
    **Stays Right:** {places, each a path, its section after it (`specs/methodology/working-files/retired-phrase.md § Retired Phrase`)}

## Impact on the Application Specs

{this section only in a canon design, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it}

{a list of items, each in the form `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` gives one. Beside them stands what `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has the part hold for the user's choice to research the application.}

## Design Log Entries

{this section only once the design's first entry is appended, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it, left out with its heading until then. It holds the entries `--log-entry` appends (`specs/methodology/working-files/design-log-entry.md § Design Log Entry`).}

## Out of Scope

- **{what the item leaves out (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)}.** {why it is left out, and where it goes where it is a stage or hands work on (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)} ({the citation of the steer approving it, whose Changes holds `Out of Scope item` (`specs/methodology/working-files/steering-decision.md § Steering Decision`)}). {what of the design's own words could be read to include it (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)}

## Kept Observations

{kept once the builder keeps its first observation, left out with its heading otherwise (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`): this note removed with its braces}

**Records:**
  - **Name:** {the observation's slug (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Source:** {the Finding holding it, or the log's last Entry as the builder noticed it outside a check (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Description:** {the observation, in words needing no report to be read (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Recommended Triage:** {the triage the builder recommends (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Recommendation Reason:** {why (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Triage:** {left out while it is open: the latest triage the user gave it (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Route:** {kept where its Triage is folded in or handed on: the steer, the design or the follow-up (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **User Words:** {kept where its Triage is other than open: the user's words, quoted (`specs/methodology/working-files/kept-observation.md § Kept Observation`)}
