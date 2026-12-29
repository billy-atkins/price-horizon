## Test Fixtures

**Records:**
  - **Fixture:** harbor-tides \
    **Holds:** a Markdown file titled Tides of one section, Springs, holding one sentence \
    **Snippet:**

      ```markdown
      # Tides

      ## Springs

      A spring tide rises highest.
      ```

  - **Fixture:** harbor-readme-citing-by-link \
    **Holds:** a Markdown file titled The Harbor whose third line refers to the section Springs of `docs/tides.md` in a code span carrying the link `/docs/tides.md#springs` \
    **Snippet:**

      ```markdown
      # The Harbor

      A boat leaves at high water ([`docs/tides.md § Springs`](/docs/tides.md#springs)).
      ```

  - **Fixture:** harbor-readme-citing-bare \
    **Holds:** a Markdown file titled The Harbor whose third line refers to the section Springs of `docs/tides.md` in a code span carrying no link \
    **Snippet:**

      ```markdown
      # The Harbor

      A boat leaves at high water (`docs/tides.md § Springs`).
      ```

  - **Fixture:** harbor-readme-citing-by-a-stale-link \
    **Holds:** a Markdown file titled The Harbor whose third line refers to the section Springs of `docs/tides.md` in a code span carrying the link `/docs/tides.md#neaps` \
    **Snippet:**

      ```markdown
      # The Harbor

      A boat leaves at high water ([`docs/tides.md § Springs`](/docs/tides.md#neaps)).
      ```

  - **Fixture:** harbor-readme-citing-a-script-bare \
    **Holds:** a Markdown file titled The Harbor whose third line refers to `tools/tide.py`, a file of Python, in a code span carrying no link \
    **Snippet:**

      ```markdown
      # The Harbor

      The tide is worked out ahead (`tools/tide.py`).
      ```

  - **Fixture:** harbor-citation-in-front-matter \
    **Holds:** a linked citation of Springs in front matter on line 2 and the same citation on line 5 in the body \
    **Snippet:**

      ```markdown
      ---
      source: [`docs/tides.md § Springs`](/docs/tides.md#springs)
      ---

      [`docs/tides.md § Springs`](/docs/tides.md#springs)
      ```

  - **Fixture:** harbor-citation-in-a-quotation \
    **Holds:** a linked citation of Springs inside a quoted tilde fence on line 2 and the same citation on line 5 outside it \
    **Snippet:**

      ```markdown
      > ~~~
      > [`docs/tides.md § Springs`](/docs/tides.md#springs)
      > ~~~

      [`docs/tides.md § Springs`](/docs/tides.md#springs)
      ```
