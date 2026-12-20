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
    **Holds:** a design excerpt with a ferry citation and a headed fixture file containing an invented harbor citation \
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
    **Holds:** a file without the Test Fixtures heading, with a nested schedule and a later pier record \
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
    **Holds:** a headed schedule with equal inner and outer fence lengths and a later record \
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
    **Holds:** a headed schedule with a longer outer fence and a later record \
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
    **Holds:** a headed quay record with a trailing nonbreaking space on the records line \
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
    **Holds:** a schedule whose closing fence lines up with the enclosing fence \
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
    **Holds:** a quay record with a backtick in the language tag \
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
    **Holds:** a quay record with a short opening delimiter \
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
