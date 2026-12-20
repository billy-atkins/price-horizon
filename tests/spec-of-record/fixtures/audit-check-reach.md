## Test Fixtures

**Records:**
  - **Fixture:** ferry-audits-each-with-a-reach \
    **Holds:** a Markdown file whose section Specification Reading Checks holds a table with the header Audit, Reach and Enforces and two rows, Timetable declaring `local` and Crossings declaring `compared` \
    **Snippet:**

      ```markdown
      ## Semantic Check Methods

      ### Specification Reading Checks

      | Audit | Reach | Enforces |
      |---|---|---|
      | Timetable | `local` | `specs/methodology/timetable.md § Timetable` |
      | Crossings | `compared` | `specs/methodology/crossings.md § Crossings` |
      ```

  - **Fixture:** ferry-audit-without-a-reach \
    **Holds:** a Markdown file whose section Specification Reading Checks holds a table with the header Audit, Reach and Enforces and two rows, Timetable declaring `local` and Crossings whose Reach cell is empty \
    **Snippet:**

      ```markdown
      ## Semantic Check Methods

      ### Specification Reading Checks

      | Audit | Reach | Enforces |
      |---|---|---|
      | Timetable | `local` | `specs/methodology/timetable.md § Timetable` |
      | Crossings | | `specs/methodology/crossings.md § Crossings` |
      ```

  - **Fixture:** ferry-audit-with-another-reach \
    **Holds:** a Markdown file whose section Specification Reading Checks holds a table with the header Audit, Reach and Enforces and two rows, Timetable declaring `local` and Crossings declaring `harbor-wide`, a value outside the three \
    **Snippet:**

      ```markdown
      ## Semantic Check Methods

      ### Specification Reading Checks

      | Audit | Reach | Enforces |
      |---|---|---|
      | Timetable | `local` | `specs/methodology/timetable.md § Timetable` |
      | Crossings | `harbor-wide` | `specs/methodology/crossings.md § Crossings` |
      ```

  - **Fixture:** ferry-code-check-without-a-reach \
    **Holds:** a Markdown file whose section Code Reading Checks holds a table with the header Check, How, Reach and Enforces and one row, Moorings, whose Reach cell is empty \
    **Snippet:**

      ```markdown
      ## Code Reading Checks

      | Check | How | Reach | Enforces |
      |---|---|---|---|
      | Moorings | reading | | `specs/methodology/moorings.md § Moorings` |
      ```
