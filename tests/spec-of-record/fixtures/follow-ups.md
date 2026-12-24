## Test Fixtures

**Records:**
  - **Fixture:** duplicate-tides \
    **Holds:** two tide entries with one name, the introduction "Tides." and an empty location \
    **Snippet:**

      ```markdown
      # Follow-ups

      Tides.

      ## Medium

      ### tides

      **Status:** not-started \
      **Category:** tide charts \
      **Location:**

      Check tides.

      ### tides

      **Status:** in-progress \
      **Category:** tide charts \
      **Location:** docs/guide.md

      Keep the second tide chart.
      ```

  - **Fixture:** external-tide-header \
    **Holds:** an introduction linking to a different host with the same path as the follow-up rule \
    **Snippet:**

      ```markdown
      # Follow-ups

      Work under [A Follow-up](https://example.org/specs/methodology/working-files/follow-up.md#a-follow-up).
      ```

  - **Fixture:** unclosed-tide-example \
    **Holds:** a tide entry with an opening code fence followed by a boat entry \
    **Snippet:**

      ````markdown
      # Follow-ups

      Optional work recorded under [A Follow-up](/specs/methodology/working-files/follow-up.md#a-follow-up).

      ## Low

      ### tides

      **Status:** not-started \
      **Category:** charts \
      **Location:** docs/guide.md

      Check tides.

      ```python

      ### boats

      **Status:** not-started \
      **Category:** ferry \
      **Location:** docs/boats.md

      Check boats.
      ````

  - **Fixture:** tide-repairs \
    **Holds:** a citation in indented code, an unclosed example and a second entry without a location \
    **Snippet:**

      ````markdown
      # Follow-ups

          [A Follow-up](/specs/methodology/working-files/follow-up.md#a-follow-up)

      ## Low

      ### tides

      **Status:** not-started \
      **Category:** charts \
      **Location:** docs/guide.md

      Check tides.

      ~~~

      ### boats

      **Status:** not-started \
      **Category:** ferry \
      **Location:**

      Check boats.
      ````
