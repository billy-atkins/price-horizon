## Test Fixtures

**Records:**
  - **Fixture:** ferry-targeted-catalog \
    **Holds:** a project's specification reading table of three audits reading `documentation`: Placement declaring the reach `local`, Glossary terms `compared` and Finished style `canon-wide` \
    **Snippet:**

      ```markdown
      ## Semantic Check Methods

      ### Specification Reading Checks

      | Audit | Reads | Reach | Enforces |
      |---|---|---|---|
      | Placement | `documentation` | `local` | Ferry placement rules |
      | Glossary terms | `documentation` | `compared` | Ferry glossary rules |
      | Finished style | `documentation` | `canon-wide` | Ferry style rules |
      ```

  - **Fixture:** ferry-targeted-catalog-placement-revised \
    **Holds:** the same reading table, its Placement row's Enforces rewritten \
    **Snippet:**

      ```markdown
      ## Semantic Check Methods

      ### Specification Reading Checks

      | Audit | Reads | Reach | Enforces |
      |---|---|---|---|
      | Placement | `documentation` | `local` | Ferry placement rules, and where a timetable goes |
      | Glossary terms | `documentation` | `compared` | Ferry glossary rules |
      | Finished style | `documentation` | `canon-wide` | Ferry style rules |
      ```

  - **Fixture:** ferry-guide-two-crossings \
    **Holds:** a guide whose section Crossings holds the subsections Morning and Evening, each giving a crossing's times, and whose section Fares gives the fare \
    **Snippet:**

      ```markdown
      ## Crossings

      The ferry crosses twice a day.

      ### Morning

      The morning ferry leaves the harbour at seven and reaches the island by eight.

      ### Evening

      The evening ferry leaves the island at six and reaches the harbour by seven.

      ## Fares

      A return fare costs four pounds, paid on board.
      ```

  - **Fixture:** ferry-guide-morning-changed \
    **Holds:** the same guide, its Morning subsection adding the Sunday crossing \
    **Snippet:**

      ```markdown
      ## Crossings

      The ferry crosses twice a day.

      ### Morning

      The morning ferry leaves the harbour at seven and reaches the island by eight.

      On Sundays the morning ferry leaves at nine.

      ### Evening

      The evening ferry leaves the island at six and reaches the harbour by seven.

      ## Fares

      A return fare costs four pounds, paid on board.
      ```

  - **Fixture:** ferry-guide-both-changed \
    **Holds:** the same guide, its Morning and its Evening subsections each adding a Sunday line \
    **Snippet:**

      ```markdown
      ## Crossings

      The ferry crosses twice a day.

      ### Morning

      The morning ferry leaves the harbour at seven and reaches the island by eight.

      On Sundays the morning ferry leaves at nine.

      ### Evening

      The evening ferry leaves the island at six and reaches the harbour by seven.

      On Sundays the evening ferry does not run.

      ## Fares

      A return fare costs four pounds, paid on board.
      ```

  - **Fixture:** ferry-notes \
    **Holds:** a second documentation file, on the harbour's car park, citing nothing in the guide \
    **Snippet:**

      ```markdown
      # Harbour Notes

      The harbour's car park opens an hour before the first crossing.
      ```

  - **Fixture:** ferry-notes-revised \
    **Holds:** the second documentation file, its car park closing at dusk \
    **Snippet:**

      ```markdown
      # Harbour Notes

      The harbour's car park opens an hour before the first crossing and closes at dusk.
      ```

  - **Fixture:** targeted-run-report \
    **Holds:** a targeted run's report of the ferry audit, its Check Inventory, its Check Evidence Records and its Case Results standing as INVENTORY, RECORDS and RESULTS, which a test fills from the run's assignment \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      INVENTORY
      ```

      ## Check Evidence Records

      **Records:**
      RECORDS

      ## Case Results

      ```json
      RESULTS
      ```

      ## Review Observations

      none
      ````

  - **Fixture:** targeted-run-triage \
    **Holds:** the triage of the design ferry-times-in-the-guide's audit-specs-N entry, reading the targeted run's report run-N, N standing for the entry's count \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** audit-specs-N

      ## Reading

      **Reads:**
        - `.ai/tmp/audit-specs/run-N.md`
      ```
