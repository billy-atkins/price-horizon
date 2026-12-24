## Test Fixtures

**Records:**
  - **Fixture:** raw-flow \
    **Holds:** a raw flowchart declaration \
    **Snippet:**

      ````markdown
      flowchart TD
      ````

  - **Fixture:** mixed-blocks \
    **Holds:** two Mermaid blocks, one holding the word invalid and one the word good \
    **Snippet:**

      ````markdown
      ~~~mermaid
      invalid
      ~~~
      ~~~mermaid
      good
      ~~~
      ````

  - **Fixture:** batch-blocks \
    **Holds:** two Mermaid blocks, one holding the word first and one the word second \
    **Snippet:**

      ````markdown
      ~~~mermaid
      first
      ~~~
      ~~~mermaid
      second
      ~~~
      ````

  - **Fixture:** long-heading \
    **Holds:** a Mermaid block beneath a heading of the words Long heading written twenty-five times \
    **Snippet:**

      ````markdown
      ## Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading Long heading
      ~~~mermaid
      good
      ~~~
      ````

  - **Fixture:** empty-markdown \
    **Holds:** a Markdown paragraph with no fenced blocks \
    **Snippet:**

      ````markdown
      No diagrams.
      ````

  - **Fixture:** fence-closed-with-a-quotation-mark \
    **Holds:** a Mermaid block whose closing fence, on line 3, has a quotation mark attached, a later fence closing the block \
    **Snippet:**

      ````markdown
      ~~~mermaid
      good
      ~~~"
      What follows the quote.
      ~~~
      ````
