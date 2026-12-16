## Test Fixtures

**Records:**
  - **Fixture:** raw-flow \
    **Holds:** a raw flowchart declaration \
    **Snippet:**

      ````markdown
      flowchart TD
      ````

  - **Fixture:** mixed-blocks \
    **Holds:** two Mermaid blocks holding distinct renderer inputs \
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
    **Holds:** two Mermaid blocks identifying their positions \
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
    **Holds:** a Mermaid block beneath a heading longer than the preview filename budget \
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
