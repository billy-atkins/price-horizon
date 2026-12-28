## Test Fixtures

**Records:**
  - **Fixture:** records-of-every-scope \
    **Holds:** a file on what a bakery's methodology governs, its section What Spec of Record Governs holding a section Scopes of a record to each scope with its parent, spec-of-record above specs, code, documentation, working-files and other, specs above canon-specs and application-specs, and canon-specs above core-canon and skills, whose Named By fields name `AGENTS.md`, `specs/`, `README.md` and `docs/` in backticks and the other scopes' files in plain words \
    **Snippet:**

      ```markdown
      # The Bakery's Scope

      ## What Spec of Record Governs

      ### Scopes

      **Records:**
        - **Name:** spec-of-record \
          **Holds:** everything the bakery keeps

        - **Name:** specs \
          **Parent:** spec-of-record \
          **Holds:** what the bakery bakes \
          **Named By:**
            - `specs/`

        - **Name:** canon-specs \
          **Parent:** specs \
          **Holds:** how the bakery bakes \
          **Named By:**
            - the tests' folder

        - **Name:** core-canon \
          **Parent:** canon-specs \
          **Holds:** the bakery's rules \
          **Named By:**
            - the rules' folder

        - **Name:** skills \
          **Parent:** canon-specs \
          **Holds:** the bakery's tools \
          **Named By:**
            - the registry of skills

        - **Name:** application-specs \
          **Parent:** specs \
          **Holds:** the bakery's recipes \
          **Named By:**
            - the recipes' folder

        - **Name:** code \
          **Parent:** spec-of-record \
          **Holds:** the bakery's ovens \
          **Named By:**
            - the stack

        - **Name:** documentation \
          **Parent:** spec-of-record \
          **Holds:** the bakery's notices \
          **Named By:**
            - `README.md`
            - `docs/`

        - **Name:** working-files \
          **Parent:** spec-of-record \
          **Holds:** the bakery's day sheets \
          **Named By:**
            - the working files' own rules

        - **Name:** other \
          **Parent:** spec-of-record \
          **Holds:** how an agent works in the bakery \
          **Named By:**
            - `AGENTS.md`
      ```

  - **Fixture:** records-without-code \
    **Holds:** a file on what a bakery's methodology governs, its section What Spec of Record Governs holding a section Scopes of a record to every scope but code, each with its parent and naming no files \
    **Snippet:**

      ```markdown
      # The Bakery's Scope

      ## What Spec of Record Governs

      ### Scopes

      **Records:**
        - **Name:** spec-of-record \
          **Holds:** everything the bakery keeps

        - **Name:** specs \
          **Parent:** spec-of-record \
          **Holds:** what the bakery bakes

        - **Name:** canon-specs \
          **Parent:** specs \
          **Holds:** how the bakery bakes

        - **Name:** core-canon \
          **Parent:** canon-specs \
          **Holds:** the bakery's rules

        - **Name:** skills \
          **Parent:** canon-specs \
          **Holds:** the bakery's tools

        - **Name:** application-specs \
          **Parent:** specs \
          **Holds:** the bakery's recipes

        - **Name:** documentation \
          **Parent:** spec-of-record \
          **Holds:** the bakery's notices

        - **Name:** working-files \
          **Parent:** spec-of-record \
          **Holds:** the bakery's day sheets

        - **Name:** other \
          **Parent:** spec-of-record \
          **Holds:** how an agent works in the bakery
      ```

  - **Fixture:** scope-section-without-records \
    **Holds:** a file on what a bakery's methodology governs, its section What Spec of Record Governs one sentence and no section Scopes \
    **Snippet:**

      ```markdown
      # The Bakery's Scope

      ## What Spec of Record Governs

      The bakery governs its own bread.
      ```

  - **Fixture:** bakery-agent-instructions \
    **Holds:** an agent instructions file for a bakery, a title and one sentence \
    **Snippet:**

      ```markdown
      # Bakery Agent Instructions

      Read the day's order sheet before anything else.
      ```

  - **Fixture:** bakery-agent-instructions-with-the-same-faults-twice \
    **Holds:** an agent instructions file of two sections, the bakery's own and the one titled Spec of Record, each holding the same paragraph, which sets a word in bold mid-line, counts loaves, cites a section no file holds and gives the citation a link \
    **Snippet:**

      ```markdown
      # Bakery Agent Instructions

      ## The Bakery's Own

      Bake **all** three loaves by [`docs/opening-hours.md § Baking Order`](/docs/opening-hours.md#baking-order).

      ## Spec of Record

      Bake **all** three loaves by [`docs/opening-hours.md § Baking Order`](/docs/opening-hours.md#baking-order).
      ```

  - **Fixture:** bakery-agent-instructions-titling-the-added-section-otherwise \
    **Holds:** the bakery's agent instructions with the same faults in two sections, the second titled Spec-of-Record \
    **Snippet:**

      ```markdown
      # Bakery Agent Instructions

      ## The Bakery's Own

      Bake **all** three loaves by [`docs/opening-hours.md § Baking Order`](/docs/opening-hours.md#baking-order).

      ## Spec-of-Record

      Bake **all** three loaves by [`docs/opening-hours.md § Baking Order`](/docs/opening-hours.md#baking-order).
      ```

  - **Fixture:** bakery-agent-instructions-without-the-added-section \
    **Holds:** the bakery's agent instructions of its own section alone, whose paragraph holds the same faults \
    **Snippet:**

      ```markdown
      # Bakery Agent Instructions

      ## The Bakery's Own

      Bake **all** three loaves by [`docs/opening-hours.md § Baking Order`](/docs/opening-hours.md#baking-order).
      ```

  - **Fixture:** bakery-agent-instructions-with-a-section-beneath-the-added-one \
    **Holds:** the bakery's agent instructions with the same faults in two sections, a section on ovens beneath the one titled Spec of Record and a section on closing after it, each setting a word in bold mid-line \
    **Snippet:**

      ```markdown
      # Bakery Agent Instructions

      ## The Bakery's Own

      Bake **all** three loaves by [`docs/opening-hours.md § Baking Order`](/docs/opening-hours.md#baking-order).

      ## Spec of Record

      Bake **all** three loaves by [`docs/opening-hours.md § Baking Order`](/docs/opening-hours.md#baking-order).

      ### Ovens

      Heat **both** ovens.

      ## Closing

      Sweep **all** floors.
      ```

  - **Fixture:** bakery-readme \
    **Holds:** a bakery's readme, a title and one sentence \
    **Snippet:**

      ```markdown
      # The Corner Bakery

      The shop opens at seven and closes when the bread runs out.
      ```

  - **Fixture:** bakery-opening-hours \
    **Holds:** a page of a bakery's documentation on its opening hours, a title and one sentence \
    **Snippet:**

      ```markdown
      # Opening Hours

      The shop opens at seven each morning but Sunday.
      ```
