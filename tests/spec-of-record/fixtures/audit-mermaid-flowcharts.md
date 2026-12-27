## Test Fixtures

**Records:**
  - **Fixture:** mermaid-flowchart-after-its-configuration \
    **Holds:** a Markdown file on a harbor holding a mermaid block that opens with a block of configuration and then declares a flowchart of two nodes \
    **Snippet:**

      ````markdown
      # The Harbor

      ```mermaid
      ---
      config:
        layout: elk
      ---
      flowchart TD
        Quay --> Pontoon
      ```
      ````

  - **Fixture:** mermaid-sequence-diagram \
    **Holds:** a Markdown file on a harbor holding a mermaid block that declares a sequence diagram of one message between two participants \
    **Snippet:**

      ````markdown
      # The Harbor

      ```mermaid
      sequenceDiagram
        Skipper->>Harbormaster: asks for a berth
      ```
      ````

  - **Fixture:** mermaid-flowchart-styled-after-its-layout \
    **Holds:** a mermaid block whose front matter names the dagre layout and whose flowchart gives the class moored before naming it \
    **Snippet:**

      ````markdown
      ```mermaid
      ---
      config:
        layout: dagre
      ---
      flowchart TD
        boat --> berth
        classDef moored fill:#eef
        class boat,berth moored
      ```
      ````

  - **Fixture:** mermaid-flowchart-of-no-layout \
    **Holds:** a mermaid block opening on line 1 with no front matter, its flowchart giving the class moored before naming it \
    **Snippet:**

      ````markdown
      ```mermaid
      flowchart TD
        boat --> berth
        classDef moored fill:#eef
        class boat,berth moored
      ```
      ````

  - **Fixture:** mermaid-flowchart-styled-late \
    **Holds:** a mermaid block whose front matter names the dagre layout, its flowchart naming the class moored on line 8 and giving it on line 9 \
    **Snippet:**

      ````markdown
      ```mermaid
      ---
      config:
        layout: dagre
      ---
      flowchart TD
        boat --> berth
        class boat,berth moored
        classDef moored fill:#eef
      ```
      ````
