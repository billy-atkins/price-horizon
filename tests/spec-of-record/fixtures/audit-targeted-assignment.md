## Test Fixtures

**Records:**
  - **Fixture:** ferry-targeted-catalog \
    **Holds:** a project's specification reading table of three audits reading `documentation`: Placement, Glossary terms and Finished style \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Placement | `documentation` | Ferry placement rules |
      | Glossary terms | `documentation` | Ferry glossary rules |
      | Finished style | `documentation` | Ferry style rules |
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
    **Holds:** a guide on a ferry's crossings and fares, its section Crossings holding the subsections Morning and Evening, Morning alone naming a Sunday crossing \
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
    **Holds:** a guide on a ferry's crossings and fares, its section Crossings holding the subsections Morning and Evening, each with a line on Sundays \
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
    **Holds:** harbour notes of one sentence, on the harbour's car park closing at dusk \
    **Snippet:**

      ```markdown
      # Harbour Notes

      The harbour's car park opens an hour before the first crossing and closes at dusk.
      ```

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
