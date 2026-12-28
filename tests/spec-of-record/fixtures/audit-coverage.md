## Test Fixtures

**Records:**
  - **Fixture:** index-of-a-harbor-methodology \
    **Holds:** an index titled How the Harbor Works, a table of three rows naming the files `tides.md`, `moorings.md` and `code.md` \
    **Snippet:**

      ```markdown
      # How the Harbor Works

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `tides.md` | When the water rises |
      | `moorings.md` | Where a boat lies |
      | `code.md` | How the harbor's code is written |
      ```

  - **Fixture:** harbor-tides-of-two-sections \
    **Holds:** a Markdown file titled Tides of a section Tides holding one sentence and, under it, a section Springs holding one sentence \
    **Snippet:**

      ```markdown
      # Tides

      ## Tides

      The harbor keeps a table of tides.

      ### Springs

      A spring tide rises highest.
      ```

  - **Fixture:** harbor-tides-with-neap-tides \
    **Holds:** a Markdown file titled Tides of a section Tides holding one sentence, then a section Neap Tides holding one sentence \
    **Snippet:**

      ```markdown
      # Tides

      ## Tides

      The harbor keeps a table of tides.

      ## Neap Tides

      A neap tide rises least.
      ```

  - **Fixture:** harbor-moorings-section \
    **Holds:** a Markdown file titled Moorings of one section, Moorings, holding one sentence \
    **Snippet:**

      ```markdown
      # Moorings

      ## Moorings

      Each boat takes one mooring.
      ```

  - **Fixture:** harbor-audits-naming-tides \
    **Holds:** a Markdown file titled Audit the Harbor whose section Specification Reading Checks holds a table with the header Audit and Enforces and one row, its Enforces cell citing `specs/methodology/tides.md § Tides` \
    **Snippet:**

      ```markdown
      # Audit the Harbor

      ## Specification Reading Checks

      | Audit | Enforces |
      |---|---|
      | Tide table | `specs/methodology/tides.md § Tides` |
      ```

  - **Fixture:** harbor-audits-without-enforces \
    **Holds:** a Markdown file titled Audit the Harbor whose section Specification Reading Checks holds a table with the header Audit and Reads and one row, its Reads cell citing `specs/methodology/tides.md § Tides` \
    **Snippet:**

      ```markdown
      # Audit the Harbor

      ## Specification Reading Checks

      | Audit | Reads |
      |---|---|
      | Tide table | `specs/methodology/tides.md § Tides` |
      ```

  - **Fixture:** harbor-skipped-steps \
    **Holds:** a Markdown file titled Rules and Skills whose section Rules and Skills holds a section Skipped Steps of one record, a boat left unmoored, its Sections citing `specs/methodology/moorings.md § Moorings` \
    **Snippet:**

      ```markdown
      # Rules and Skills

      ## Rules and Skills

      ### Skipped Steps

      **Records:**
        - **Failure:** a boat left unmoored \
          **Sections:**
            - `specs/methodology/moorings.md § Moorings`

          **Rule:** `specs/methodology/moorings.md § Moorings` \
          **Leaves:** a boat adrift by its mooring \
          **Caught By:**
            - the user
      ```

  - **Fixture:** registry-of-a-mooring-skill \
    **Holds:** a registry of skills titled Registered Skills, a section Skill Registrations of one record registering the skill `moor-a-boat` \
    **Snippet:**

      ```markdown
      ## Registered Skills

      ### Skill Registrations

      **Records:**
        - **Skill:** moor-a-boat \
          **The Rules It Serves:**
            - Moors a boat
      ```

  - **Fixture:** mooring-skill \
    **Holds:** a skill file opening with front matter naming `moor-a-boat`, then a title and a Workflow section of one step citing `specs/methodology/moorings.md § Moorings` \
    **Snippet:**

      ```markdown
      ---
      name: moor-a-boat
      description: Moor a boat. Use when a boat comes in.
      ---

      # Moor a Boat

      ## Workflow

      **Tie the line.** Tie it as `specs/methodology/moorings.md § Moorings` has it.
      ```

  - **Fixture:** mooring-skill-citing-a-shared-step \
    **Holds:** a skill file opening with front matter naming `moor-a-boat`, then a title and a Workflow section of one step referring to the section Coming In of the harbor's shared steps \
    **Snippet:**

      ```markdown
      ---
      name: moor-a-boat
      description: Moor a boat. Use when a boat comes in.
      ---

      # Moor a Boat

      ## Workflow

      **Come in.** Take `specs/methodology/design-workflow/builders-steps.md § The Harbor's Steps § Coming In`.
      ```

  - **Fixture:** mooring-skill-citing-the-shared-steps-whole \
    **Holds:** a skill file opening with front matter naming `moor-a-boat`, then a title and a Workflow section of one step referring to the top section of the harbor's shared steps \
    **Snippet:**

      ```markdown
      ---
      name: moor-a-boat
      description: Moor a boat. Use when a boat comes in.
      ---

      # Moor a Boat

      ## Workflow

      **Come in.** Read `specs/methodology/design-workflow/builders-steps.md § The Harbor's Steps`.
      ```

  - **Fixture:** harbor-shared-steps \
    **Holds:** a section The Harbor's Steps holding two steps, Coming In referring to the step Tying Up, and Tying Up referring to Coming In and citing `specs/methodology/moorings.md § Moorings` \
    **Snippet:**

      ```markdown
      ## The Harbor's Steps

      Each skill of the harbor takes these.

      ### Coming In

      Slow the boat, then take `§ The Harbor's Steps § Tying Up`.

      ### Tying Up

      After `§ The Harbor's Steps § Coming In`, tie the line as `specs/methodology/moorings.md § Moorings` has it.
      ```

  - **Fixture:** harbor-code-checks \
    **Holds:** a Markdown file titled Verify the Harbor's Code whose section Code Reading Checks holds a table with the header Check and Enforces and one row, its Enforces cell citing `specs/methodology/code.md § Harbor Code` \
    **Snippet:**

      ```markdown
      # Verify the Harbor's Code

      ## Code Reading Checks

      | Check | Enforces |
      |---|---|
      | Code kept plain | `specs/methodology/code.md § Harbor Code` |
      ```

  - **Fixture:** harbor-code-checks-naming-neap-tides \
    **Holds:** a Markdown file titled Verify the Harbor's Code whose section Code Reading Checks holds a table with the header Check and Enforces and two rows, one Enforces cell citing `specs/methodology/code.md § Harbor Code` and the other a section of another file, `specs/methodology/tides.md § Neap Tides` \
    **Snippet:**

      ```markdown
      # Verify the Harbor's Code

      ## Code Reading Checks

      | Check | Enforces |
      |---|---|
      | Code kept plain | `specs/methodology/code.md § Harbor Code` |
      | Neap tides told | `specs/methodology/tides.md § Neap Tides` |
      ```

  - **Fixture:** harbor-code-section \
    **Holds:** a Markdown file titled Code of one section, Harbor Code, holding one sentence \
    **Snippet:**

      ```markdown
      # Code

      ## Harbor Code

      The harbor's code is kept plain.
      ```

  - **Fixture:** harbor-code-and-lamp-code-sections \
    **Holds:** a Markdown file titled Code of two sections, Harbor Code and Lamp Code, each holding one sentence \
    **Snippet:**

      ```markdown
      # Code

      ## Harbor Code

      The harbor's code is kept plain.

      ## Lamp Code

      The lamp's code is kept short.
      ```

  - **Fixture:** harbor-audits-naming-tides-and-lamp-code \
    **Holds:** a Markdown file titled Audit the Harbor whose section Specification Reading Checks holds a table with the header Audit and Enforces and two rows, one Enforces cell citing `specs/methodology/tides.md § Tides` and the other `specs/methodology/code.md § Lamp Code` \
    **Snippet:**

      ```markdown
      # Audit the Harbor

      ## Specification Reading Checks

      | Audit | Enforces |
      |---|---|
      | Tide table | `specs/methodology/tides.md § Tides` |
      | Lamp code | `specs/methodology/code.md § Lamp Code` |
      ```
