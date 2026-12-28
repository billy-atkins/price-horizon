## Test Fixtures

**Records:**
  - **Fixture:** ferry-targeted-catalog \
    **Holds:** a project's specification reading table of one audit, Finished style, reading `documentation` \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Finished style | `documentation` | Ferry style rules |
      ```

  - **Fixture:** ferry-guide-two-crossings \
    **Holds:** a guide whose section Crossings holds the subsections Morning and Evening, each giving a crossing's times and neither naming a Sunday \
    **Snippet:**

      ```markdown
      ## Crossings

      ### Morning

      The morning ferry leaves the harbour at seven and reaches the island by eight.

      ### Evening

      The evening ferry leaves the island at six and reaches the harbour by seven.
      ```

  - **Fixture:** ferry-guide-morning-changed \
    **Holds:** a guide whose section Crossings holds the subsections Morning and Evening, Morning alone naming a Sunday crossing \
    **Snippet:**

      ```markdown
      ## Crossings

      ### Morning

      The morning ferry leaves the harbour at seven and reaches the island by eight.

      On Sundays the morning ferry leaves at nine.

      ### Evening

      The evening ferry leaves the island at six and reaches the harbour by seven.
      ```

  - **Fixture:** ferry-guide-both-changed \
    **Holds:** a guide whose section Crossings holds the subsections Morning and Evening, each with a line on Sundays \
    **Snippet:**

      ```markdown
      ## Crossings

      ### Morning

      The morning ferry leaves the harbour at seven and reaches the island by eight.

      On Sundays the morning ferry leaves at nine.

      ### Evening

      The evening ferry leaves the island at six and reaches the harbour by seven.

      On Sundays the evening ferry does not run.
      ```

  - **Fixture:** ferry-notes \
    **Holds:** harbour notes of one sentence, on when the harbour's car park opens, citing no file \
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

  - **Fixture:** ferry-time-repaired \
    **Holds:** the new departure rule after correction of its time zone, under the Morning heading \
    **Snippet:**

      ```markdown
      ## Morning

      The first crossing leaves at eight in the morning, harbour time.
      ```
