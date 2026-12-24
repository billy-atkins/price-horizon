## Test Fixtures

**Records:**
  - **Fixture:** headed-quay \
    **Holds:** a quay record whose snippet uses tilde fences \
    **Snippet:**

      ````markdown
      ## Test Fixtures

      **Records:**
        - **Fixture:** quay-line \
          **Holds:** one sentence naming the quay the ferry leaves from \
          **Snippet:**

            ~~~markdown
            The ferry leaves from the north quay.
            ~~~
      ````

  - **Fixture:** headed-quay-and-prose \
    **Holds:** a quay record with tilde fences and prose after the record \
    **Snippet:**

      ````markdown
      ## Test Fixtures

      **Records:**
        - **Fixture:** quay-line \
          **Holds:** one sentence naming the quay the ferry leaves from \
          **Snippet:**

            ~~~markdown
            The ferry leaves from the north quay.
            ~~~

      A line written beside the fixtures.
      ````

  - **Fixture:** repeated-fixture-heading \
    **Holds:** two Test Fixtures headings before a records list \
    **Snippet:**

      ````markdown
      ## Test Fixtures

      ## Test Fixtures

      **Records:**
        - **Fixture:** quay-line \
          **Holds:** one sentence naming the quay the ferry leaves from \
          **Snippet:**

            ```markdown
            The ferry leaves from the north quay.
            ```
      ````

  - **Fixture:** heading-without-list \
    **Holds:** a Test Fixtures heading alone \
    **Snippet:**

      ````markdown
      ## Test Fixtures
      ````

  - **Fixture:** drafting-headed-guide \
    **Holds:** a design excerpt whose Problem cites The Ferry and whose Draft holds a fixture file, the Snippet of its one fixture holding a Test Fixtures heading, an invented heading and a citation of it \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## The Problem

      See `docs/guide.md § The Ferry`.

      ## Design Plan Steps

      **Records:**
        - **Name:** write-the-input \
          **What:** `tests/spec-of-record/fixtures/guide.md` \
          **Why:** The ferry case needs an input. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/guide.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** island-stops \
                    **Holds:** a guide to a harbor \
                    **Snippet:**

                      ~~~~markdown
                      ## Test Fixtures

                      # Invented Harbor

                      See `docs/guide.md § Invented Harbor`.
                      ~~~~
                ````

          **Objectives:**
            - **Name:** ferry-case-visible
      `````

  - **Fixture:** nested-legacy \
    **Holds:** a list of fixture records with no Test Fixtures heading: a first whose Snippet holds a fenced schedule, its fences as long as the Snippet's own, and a second record after it \
    **Snippet:**

      ``````text
      **Records:**
        - **Fixture:** nested-quay \
          **Holds:** a quay note containing a fenced schedule \
          **Snippet:**

            ````markdown
                ````text
                Monday
                ````
            After the schedule.
            ````

        - **Fixture:** after-quay \
          **Holds:** a note about the pier \
          **Snippet:**

            ````markdown
            Pier closed.
            ````
      ``````

  - **Fixture:** nested-early-close \
    **Holds:** a Test Fixtures section whose first Snippet holds a fenced schedule indented four further spaces, its fences as long as the Snippet's own, and a second record after it \
    **Snippet:**

      ``````text
      ## Test Fixtures

      **Records:**
        - **Fixture:** nested-quay \
          **Holds:** a quay note containing a fenced schedule \
          **Snippet:**

            ````markdown
                ````text
                Monday
                ````
            After the schedule.
            ````

        - **Fixture:** after-quay \
          **Holds:** a note about the pier \
          **Snippet:**

            ````markdown
            Pier closed.
            ````
      ``````

  - **Fixture:** nested-protected \
    **Holds:** a Test Fixtures section whose first Snippet holds a fenced schedule, the Snippet's own fence longer than the schedule's, and a second record after it \
    **Snippet:**

      ``````text
      ## Test Fixtures

      **Records:**
        - **Fixture:** nested-quay \
          **Holds:** a quay note containing a fenced schedule \
          **Snippet:**

            `````markdown
                ````text
                Monday
                ````
            After the schedule.
            `````

        - **Fixture:** after-quay \
          **Holds:** a note about the pier \
          **Snippet:**

            ````markdown
            Pier closed.
            ````
      ``````

  - **Fixture:** headed-padded-list \
    **Holds:** a Test Fixtures section of one quay record, a nonbreaking space after its Records field \
    **Snippet:**

      ````text
      ## Test Fixtures

      **Records:** 
        - **Fixture:** quay-line \
          **Holds:** one sentence naming the quay the ferry leaves from \
          **Snippet:**

            ```markdown
            The ferry leaves from the north quay.
            ```
      ````

  - **Fixture:** nested-flush-close \
    **Holds:** a Test Fixtures section whose first Snippet holds a fenced schedule, its fences as long as the Snippet's own and indented as far, and a second record after it \
    **Snippet:**

      ``````text
      ## Test Fixtures

      **Records:**
        - **Fixture:** nested-quay \
          **Holds:** a quay note containing a fenced schedule \
          **Snippet:**

            ````markdown
            ````text
            Monday
            ````
            After the schedule.
            ````

        - **Fixture:** after-quay \
          **Holds:** a note about the pier \
          **Snippet:**

            ````markdown
            Pier closed.
            ````
      ``````

  - **Fixture:** invalid-quay-opener \
    **Holds:** a Test Fixtures section of one quay record, the opening fence of its Snippet naming the language `` mark`down ``, a backtick within it \
    **Snippet:**

      ````text
      ## Test Fixtures

      **Records:**
        - **Fixture:** quay-line \
          **Holds:** one sentence naming the quay the ferry leaves from \
          **Snippet:**

            ```mark`down
            The ferry leaves from the north quay.
            ```
      ````

  - **Fixture:** short-quay-opener \
    **Holds:** a Test Fixtures section of one quay record, the opening fence of its Snippet two backticks and the closing three \
    **Snippet:**

      ````text
      ## Test Fixtures

      **Records:**
        - **Fixture:** quay-line \
          **Holds:** one sentence naming the quay the ferry leaves from \
          **Snippet:**

            ``markdown
            The ferry leaves from the north quay.
            ```
      ````

  - **Fixture:** quay-example \
    **Holds:** a headed collection with a sample quay record inside the only snippet \
    **Snippet:**

      ~~~~~markdown
      ## Test Fixtures

      **Records:**
        - **Fixture:** quay-page \
          **Holds:** a page showing a quay record \
          **Snippet:**

            ````markdown
            ## Test Fixtures

            **Records:**
              - **Fixture:** quay-line \
                **Holds:** one sentence naming the quay the ferry leaves from \
                **Snippet:**

                  ```markdown
                  The ferry leaves from the north quay.
                  ```
            ````
      ~~~~~
