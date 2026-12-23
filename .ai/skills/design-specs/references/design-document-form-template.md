# Design Document

**Name:** {a slug (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)} \
**Version:** {this field only once the design script writes it: the version it works out from the log, left out at its default (`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`)} \
**Status:** {a state (`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`)} \
**Source:** {the user's words, quoted, or the finding (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)} \
**Scope:** {a scope a design may declare (`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`)} \
**Spawned By:** {a design document's Name, or none (`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`)} \
**Depends On Designs:** {design documents' Names, separated by semicolons, or none (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)} \
**Validated:** none

## The Problem

{the problem (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)}

## Design Goals

{`Not yet stated.` until the user agrees on the goals, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it; then:}

**Records:**
  - **Name:** {a slug (`specs/methodology/working-files/design-goal.md § Design Goal`)} \
    **Description:** {what the goal asks (`specs/methodology/working-files/design-goal.md § Design Goal`)}

## Name Bindings

{Include this section when a goal or step Objective first changes name or retires. Record its original binding and each later change as `specs/methodology/working-files/design-goal.md § Design Goal § Name Binding` specifies.}

**Records:**
  - **Binding:** {unique binding slug} \
    **Record:** {stable identity} \
    **Kind:** {goal or objective} \
    **From:** {first effective version} \
    **Name:** {spelling, omitted at retirement}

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
        **Report:** {original report cited as a place (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Assessment Source`)}

### Research Carried Forward

{Include this section only for admissions after agreeing the rebuilt goals or for an individually attributed older assessment. Use the Verdicts and Searches fields defined by `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward`. Search coverage can stand on its own for a search that returned no matches.}

**Verdicts:**
  - **Admission:** {key (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **For Major:** {current major (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **Original Goal:** {historical spelling (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **Goal:** {current goal (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **Report:** {original report (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **Fingerprint:** {report fingerprint (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **Area:** {exact area (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **Evidence Fingerprint:** {verified original area fingerprint (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **Impact:** {admitted components (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **Searches:** {renewed search keys or none (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **Attribution:** {only for a joint verdict (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)} \
    **Basis:** {comparison (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Verdict Admission`)}

**Searches:**
  - **Admission:** {key (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Search Admission`)} \
    **For Major:** {current major (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Search Admission`)} \
    **Original Goal:** {historical spelling (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Search Admission`)} \
    **Goal:** {current goal (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Search Admission`)} \
    **Report:** {original report (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Search Admission`)} \
    **Fingerprint:** {report fingerprint (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Search Admission`)} \
    **Search:** {original Search key (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Search Admission`)} \
    **Rerun Report:** {only for a rerun (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Search Admission`)} \
    **Rerun Search:** {only for a rerun (`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Search Admission`)} \
    **Basis:** {comparison of the question and the ground searched}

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
    **Drafts:** {this field only where the step owes a Draft, as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place` has one owed, a Draft for each place it drafts (`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`)}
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

{a list of items, each in the form `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` gives one, and beside them what `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has the part hold for the user's choice to research the application}

## Design Log Entries

{the entries `--log-entry` appends (`specs/methodology/working-files/design-log-entry.md § Design Log Entry`)}

## Out of Scope

- **{what the item leaves out}.** {why it is left out, and where it goes where it is a stage or hands work on} ({the citation of the steer approving it, whose Changes holds `Out of Scope item`}). {what of the design's own words could be read to include it} (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`)

## Observations

{kept once the builder keeps its first observation, left out with its heading otherwise (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`): this note removed with its braces}

**Records:**
  - **Name:** {the observation's slug (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Source:** {the Finding holding it, or the log's last Entry as the builder noticed it outside a check (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Description:** {the observation, in words needing no report to be read (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Recommended Triage:** {the triage the builder recommends (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Recommendation Reason:** {why (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Triage:** {left out while it is open: the latest triage the user gave it (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **Route:** {kept where its Triage is folded in or handed on: the steer, the design or the follow-up (`specs/methodology/working-files/kept-observation.md § Kept Observation`)} \
    **User's Words:** {kept where its Triage is other than open: the user's words, quoted (`specs/methodology/working-files/kept-observation.md § Kept Observation`)}
