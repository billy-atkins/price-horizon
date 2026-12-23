## Test Fixtures

**Records:**
  - **Fixture:** ferry-code-check-with-a-reach \
    **Holds:** a Markdown file whose section Code Reading Checks holds a table with the header Check, How, Reach and Enforces and one row, Moorings, declaring `local` \
    **Snippet:**

      ```markdown
      ## Code Reading Checks

      | Check | How | Reach | Enforces |
      |---|---|---|---|
      | Moorings | reading | `local` | `specs/methodology/moorings.md § Moorings` |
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

  - **Fixture:** ferry-code-check-with-another-reach \
    **Holds:** a Markdown file whose section Code Reading Checks holds a table with the header Check, How, Reach and Enforces and one row, Moorings, declaring `harbor-wide`, a value outside the reaches the canon gives \
    **Snippet:**

      ```markdown
      ## Code Reading Checks

      | Check | How | Reach | Enforces |
      |---|---|---|---|
      | Moorings | reading | `harbor-wide` | `specs/methodology/moorings.md § Moorings` |
      ```
