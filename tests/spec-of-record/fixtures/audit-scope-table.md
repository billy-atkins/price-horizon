## Test Fixtures

**Records:**
  - **Fixture:** scope-table-of-every-scope \
    **Holds:** a file on what a bakery's methodology governs, its section What Spec of Record Governs holding a table named Scopes of each scope with its parent, spec-of-record above specs, code, documentation, working-files and other, specs above canon-specs and application-specs, and canon-specs above core-canon and skills, whose Named By column names `AGENTS.md`, `specs/`, `README.md` and `docs/` in backticks and the other scopes' files in plain words \
    **Snippet:**

      ```markdown
      # The Bakery's Scope

      ## What Spec of Record Governs

      **Table Name:** Scopes

      | Scope | Parent | Holds | Named By |
      |---|---|---|---|
      | `spec-of-record` | none | everything the bakery keeps | |
      | `specs` | `spec-of-record` | what the bakery bakes | `specs/` |
      | `canon-specs` | `specs` | how the bakery bakes | the tests' folder |
      | `core-canon` | `canon-specs` | the bakery's rules | the rules' folder |
      | `skills` | `canon-specs` | the bakery's tools | the registry of skills |
      | `application-specs` | `specs` | the bakery's recipes | the recipes' folder |
      | `code` | `spec-of-record` | the bakery's ovens | the stack |
      | `documentation` | `spec-of-record` | the bakery's notices | `README.md` and `docs/` |
      | `working-files` | `spec-of-record` | the bakery's day sheets | the working files' own rules |
      | `other` | `spec-of-record` | how an agent works in the bakery | `AGENTS.md` |
      ```

  - **Fixture:** scope-table-without-code \
    **Holds:** a file on what a bakery's methodology governs, its section What Spec of Record Governs holding a table named Scopes of every scope but code, each with its parent, whose Named By column names `AGENTS.md`, `specs/`, `README.md` and `docs/` in backticks and the other scopes' files in plain words \
    **Snippet:**

      ```markdown
      # The Bakery's Scope

      ## What Spec of Record Governs

      **Table Name:** Scopes

      | Scope | Parent | Holds | Named By |
      |---|---|---|---|
      | `spec-of-record` | none | everything the bakery keeps | |
      | `specs` | `spec-of-record` | what the bakery bakes | `specs/` |
      | `canon-specs` | `specs` | how the bakery bakes | the tests' folder |
      | `core-canon` | `canon-specs` | the bakery's rules | the rules' folder |
      | `skills` | `canon-specs` | the bakery's tools | the registry of skills |
      | `application-specs` | `specs` | the bakery's recipes | the recipes' folder |
      | `documentation` | `spec-of-record` | the bakery's notices | `README.md` and `docs/` |
      | `working-files` | `spec-of-record` | the bakery's day sheets | the working files' own rules |
      | `other` | `spec-of-record` | how an agent works in the bakery | `AGENTS.md` |
      ```

  - **Fixture:** scope-section-without-a-table \
    **Holds:** a file on what a bakery's methodology governs, its section What Spec of Record Governs one sentence and no table \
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
