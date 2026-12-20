## Test Fixtures

**Records:**
  - **Fixture:** bakery-groups-apart \
    **Holds:** a Markdown file on a bakery of a title, a sentence, a sentence introducing a list of two items directly beneath it, and a block of two fields, each group set apart from the next by one blank line \
    **Snippet:**

      ```markdown
      # The Bakery

      The bakery opens at six.

      It sells:
      - bread
      - rolls

      **Oven:** stone \
      **Loaves:** forty
      ```

  - **Fixture:** bakery-sentence-under-its-title \
    **Holds:** a Markdown file on a bakery whose sentence stands on the line directly below its title \
    **Snippet:**

      ```markdown
      # The Bakery
      The bakery opens at six.
      ```

  - **Fixture:** bakery-list-apart-from-its-sentence \
    **Holds:** a Markdown file on a bakery whose sentence introducing a list stands one blank line above the list \
    **Snippet:**

      ```markdown
      # The Bakery

      It sells:

      - bread
      - rolls
      ```

  - **Fixture:** bakery-fields-apart \
    **Holds:** a Markdown file on a bakery holding two fields with one blank line between them \
    **Snippet:**

      ```markdown
      # The Bakery

      **Oven:** stone \

      **Loaves:** forty
      ```
