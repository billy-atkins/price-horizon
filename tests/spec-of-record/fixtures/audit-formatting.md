## Test Fixtures

**Records:**
  - **Fixture:** formatting-in-form \
    **Holds:** a list, a block of fields, an address and prose, each in form \
    **Snippet:**

      ```markdown
      The baker's list:
      - flour
      - salt

      **Name:** Ann \
      **Age:** 8

      See `specs/methodology/cakes.md § Frosting [Name: rose]`.
      ```

  - **Fixture:** formatting-star-marker \
    **Holds:** a bulleted item opened with an asterisk \
    **Snippet:**

      ```markdown
      The list:
      - flour

      Another:
      * salt
      ```

  - **Fixture:** formatting-key-gap \
    **Holds:** a field with two spaces after its key \
    **Snippet:**

      ```markdown
      **Name:**  Ann
      ```

  - **Fixture:** formatting-curly-prose \
    **Holds:** a curly apostrophe in prose \
    **Snippet:**

      ```markdown
      The baker’s list is short.
      ```

  - **Fixture:** formatting-address-spacing \
    **Holds:** a Spec of Record address with no space after its section mark \
    **Snippet:**

      ```markdown
      See `specs/methodology/cakes.md §Frosting`.
      ```

  - **Fixture:** formatting-curly-cell \
    **Holds:** a curly apostrophe in a table's cell \
    **Snippet:**

      ```markdown
      | Town | Note |
      |---|---|
      | Leeds | it’s north |
      ```

  - **Fixture:** formatting-field-list-out \
    **Holds:** a field's list at its key's indentation, which the check of a block of fields reports \
    **Snippet:**

      ```markdown
      **Cities:**
      - Kingston
      - Leeds
      ```
