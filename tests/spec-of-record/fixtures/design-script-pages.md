## Test Fixtures

**Records:**
  - **Fixture:** walkers-notes \
    **Holds:** a page of notes, one sentence saying the north quay is slippery after rain \
    **Snippet:**

      ```markdown
      # Notes

      A walker's notes: the north quay is slippery after rain.
      ```

  - **Fixture:** notes-citing-nothing \
    **Holds:** a page of notes holding one sentence, no reference and no word of a quay \
    **Snippet:**

      ```markdown
      # Notes

      No citation stands here.
      ```

  - **Fixture:** notes-citing-the-ferry \
    **Holds:** a page of notes whose one sentence refers to the section The Ferry of docs/guide.md, the reference carrying no link \
    **Snippet:**

      ```markdown
      # Notes

      The ferry's quay is named in `docs/guide.md § The Ferry`.
      ```

  - **Fixture:** notes-citing-the-pilot-skill \
    **Holds:** a page of notes naming in backticks, with no link, the directory of a skill, that of the methodology and one beneath it \
    **Snippet:**

      ```markdown
      # Notes

      Use `.ai/skills/pilot/` to plan the crossing.

      The rules in `specs/methodology/` include `specs/methodology/pilotage/`.
      ```

  - **Fixture:** spring-tides-page \
    **Holds:** a page titled Spring Tides, holding one sentence \
    **Snippet:**

      ```markdown
      # Spring Tides

      The spring tide runs high.
      ```

  - **Fixture:** guide-draft \
    **Holds:** a draft of a guide, holding a section The Ferry of one sentence \
    **Snippet:**

      ```markdown
      # A Draft of the Guide

      ## The Ferry

      A draft kept among the skills' own output.
      ```

  - **Fixture:** birds-spec \
    **Holds:** a spec titled Birds in two sections, The Heron and The Egret, each one sentence of nine words or more, with no reference \
    **Snippet:**

      ```markdown
      # Birds

      ## The Heron

      The heron stands in the reeds at dusk and waits.

      ## The Egret

      The egret wades the shallows at first light alone.
      ```

  - **Fixture:** birds-spec-carrying-links \
    **Holds:** a spec titled Birds in two sections, The Heron and The Egret, each one sentence referring to the other section of specs/birds.md, each reference carrying its link \
    **Snippet:**

      ```markdown
      # Birds

      ## The Heron

      The heron stands in the reeds at dusk, where [`specs/birds.md § The Egret`](/specs/birds.md#the-egret) has its neighbour wade.

      ## The Egret

      The egret wades the shallows at first light, far from the reeds of [`specs/birds.md § The Heron`](/specs/birds.md#the-heron).
      ```

  - **Fixture:** index-row-of-the-tides-page \
    **Holds:** one row of a directory's index, naming the page tides.md \
    **Snippet:**

      ```markdown
      | `tides.md` | the tides of the island |
      ```

  - **Fixture:** sentence-citing-the-ferry \
    **Holds:** one sentence referring to the guide's section The Ferry \
    **Snippet:**

      ```markdown
      The ferry stands in `docs/guide.md § The Ferry`.
      ```

  - **Fixture:** ferry-reading-units-one-reading-a-change \
    **Holds:** the table of the reading units of a project, one of its two checks reading a change \
    **Snippet:**

      ```markdown
      ## Reading Units

      | Audit | Unit | Reads Changes |
      |---|---|---|
      | Placement | each file | false |
      | Finished style | each section | true |
      ```

  - **Fixture:** ferry-code-checks-one-reading-a-change \
    **Holds:** the table of the code's checks of a project, one of its two checks reading a change and the other's How naming one \
    **Snippet:**

      ```markdown
      ## Code Reading Checks

      | Check | How | Reads Changes | Enforces |
      |---|---|---|---|
      | Terms defined | reading, a change against what it replaced aside | false | Ferry terms |
      | Revise, Never Patch | reading | true | Ferry patches |
      ```

  - **Fixture:** ferry-reading-units-before-the-column \
    **Holds:** the table of the reading units of a project as a commit held it before the table said which check reads a change, its two checks Placement and Finished style \
    **Snippet:**

      ```markdown
      ## Reading Units

      | Audit | Unit |
      |---|---|
      | Placement | each file |
      | Finished style | each section |
      ```

  - **Fixture:** ferry-method-reading-a-change \
    **Holds:** a check's method saying that a change is read against what it replaced \
    **Snippet:**

      ```markdown
      ## Finished Style

      A change is read against what it replaced.
      ```

  - **Fixture:** ferry-code-checks-before-the-column \
    **Holds:** the table of the code's checks of a project as a commit held it before the table said which check reads a change, the How of one of its two checks saying so \
    **Snippet:**

      ```markdown
      ## Code Reading Checks

      | Check | How | Enforces |
      |---|---|---|
      | Terms defined | reading | Ferry terms |
      | Revise, Never Patch | reading, a change against what it replaced | Ferry patches |
      ```

  - **Fixture:** ferry-residue-in-a-table \
    **Holds:** the finished style of a project as a commit held it before its drafting residue patterns were records, a table of one pattern whose Example quotes "for the season," \
    **Snippet:**

      ```markdown
      ## What a Finished Spec Reads Like

      | Pattern | Example | Instead |
      |---|---|---|
      | Hedged framing | "for the season," | state the hours |
      ```

  - **Fixture:** crossing-flowchart \
    **Holds:** a Mermaid block holding a flowchart of no node \
    **Snippet:**

      ````markdown
      ```mermaid
      flowchart LR
      ```
      ````

  - **Fixture:** sentence-naming-no-page \
    **Holds:** one sentence naming no page and no section \
    **Snippet:**

      ```markdown
      The ferry runs hourly.
      ```

  - **Fixture:** sentence-added-to-a-design \
    **Holds:** one sentence saying the guide keeps the times in one place \
    **Snippet:**

      ```markdown
      The guide keeps the times in one place.
      ```
