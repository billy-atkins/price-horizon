## Test Fixtures

**Records:**
  - **Fixture:** plain-writing-with-both-word-tables \
    **Holds:** a Markdown file titled Plain Writing whose section Clear Prose holds a table named Emphasis Words of one term, truly, and a table named Generic Terms of one term, thing \
    **Snippet:**

      ```markdown
      # Plain Writing

      ## Clear Prose

      A menu says what each dish is.

      **Table Name:** Emphasis Words \
      **Reference Key:** Term

      | Term | Instead |
      |---|---|
      | truly | the plain claim |

      **Table Name:** Generic Terms \
      **Reference Key:** Term

      | Term | Instead |
      |---|---|
      | thing | the dish's name |
      ```

  - **Fixture:** plain-writing-with-one-word-table \
    **Holds:** a Markdown file titled Plain Writing whose section Clear Prose holds a table named Emphasis Words of one term, truly, and a table named Vague Words of one term, thing \
    **Snippet:**

      ```markdown
      # Plain Writing

      ## Clear Prose

      A menu says what each dish is.

      **Table Name:** Emphasis Words \
      **Reference Key:** Term

      | Term | Instead |
      |---|---|
      | truly | the plain claim |

      **Table Name:** Vague Words \
      **Reference Key:** Term

      | Term | Instead |
      |---|---|
      | thing | the dish's name |
      ```

  - **Fixture:** plain-writing-without-word-tables \
    **Holds:** a Markdown file titled Plain Writing whose section Clear Prose holds one sentence and no table \
    **Snippet:**

      ```markdown
      # Plain Writing

      ## Clear Prose

      A menu says what each dish is.
      ```

  - **Fixture:** plain-writing-with-its-terms-written-last \
    **Holds:** a Markdown file titled Plain Writing whose section Clear Prose holds a table named Emphasis Words of one term, truly, and a table named Generic Terms of one term, thing, each keyed by its last column, Term \
    **Snippet:**

      ```markdown
      # Plain Writing

      ## Clear Prose

      A menu says what each dish is.

      **Table Name:** Emphasis Words \
      **Reference Key:** Term

      | Instead | Term |
      |---|---|
      | the plain claim | truly |

      **Table Name:** Generic Terms \
      **Reference Key:** Term

      | Instead | Term |
      |---|---|
      | the dish's name | thing |
      ```
