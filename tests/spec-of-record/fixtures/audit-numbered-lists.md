## Test Fixtures

**Records:**
  - **Fixture:** lists-without-numbers \
    **Holds:** a Markdown file on a bakery holding a bold lead-in, a list of hyphen items, a sentence opening with a number of loaves, and a fenced block holding a numbered list \
    **Snippet:**

      ````markdown
      # The Bakery

      **Dough is mixed by hand.** The bakers mix it at night.

      - Mix the dough.
      - Shape the loaves.

      Twelve loaves fill a tray.

      ```text
      1. Mix the dough.
      2. Shape the loaves.
      ```
      ````

  - **Fixture:** numbered-bold-lead-in \
    **Holds:** a Markdown file on a bakery whose paragraph opens with a bold lead-in opening with a number and a period \
    **Snippet:**

      ```markdown
      # The Bakery

      **1. Mix.** The dough is mixed by hand.
      ```

  - **Fixture:** numbered-list-item-with-a-period \
    **Holds:** a Markdown file on a bakery holding a list of one item marked by a number and a period \
    **Snippet:**

      ```markdown
      # The Bakery

      1. Mix the dough.
      ```

  - **Fixture:** numbered-list-item-with-a-parenthesis \
    **Holds:** a Markdown file on a bakery holding a list of one item marked by a number and a closing parenthesis \
    **Snippet:**

      ```markdown
      # The Bakery

      2) Shape the loaves.
      ```
