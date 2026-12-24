## Test Fixtures

**Records:**
  - **Fixture:** fences-headings-and-citations \
    **Holds:** a Markdown text of forty lines holding a tilde fence with a heading and a backtick fence line inside it, a fence indented in a list item, a three-backtick fence nested in a six-backtick one, a fenced block quoted in a note, an indented code line, a table, two headings sharing the path Twice, a citation with two keys, a same-file citation keyed by a path, and a code span of three backticks within a line \
    **Snippet:**

      ```````markdown
      # Title

      ## First

      ~~~text
      ## Not A Heading
      ```
      still inside
      ~~~

      - an item

        ```markdown
        ## Drafted
        ```

      ``````outer
      ```inner
      held
      ```
      ``````

      > ```mermaid
      > flowchart LR
      >   a --> b
      > ```

          indented code

      | a | b |
      |---|---|

      ## Twice

      one

      ## Twice

      two `specs/a.md § A § B [Country: Canada; Tax Year: 2025]` and
      `§ Table [States.State: open]` with ```x``` inline
      ```````

  - **Fixture:** one-diagram-block \
    **Holds:** a text that is one fenced block of the language mermaid, holding one line \
    **Snippet:**

      ````markdown
      ```mermaid
      flowchart TD
      ```
      ````

  - **Fixture:** diagram-lines-unfenced \
    **Holds:** two lines of a flowchart standing in no fenced block \
    **Snippet:**

      ```text
      flowchart TD
        a --> b
      ```

  - **Fixture:** prose-beside-what-holds-none \
    **Holds:** a Markdown file whose lines 5 and 13 are its only prose: front matter at 1 to 3, a heading at 7, a fenced block of plain text at 9 to 11 and a line of indented code at 15 \
    **Snippet:**

      ````markdown
      ---
      title: Tides
      ---

      The tide turns twice a day.

      ## The Harbor Wall

      ```text
      a line held in a plain fence
      ```

      The wall holds the tide back.

          an indented line of code
      ````

  - **Fixture:** commented-typescript \
    **Holds:** a line of TypeScript beneath a line comment, `the tide in meters` \
    **Snippet:**

      ```typescript
      // the tide in meters
      const tide = 3;
      ```

  - **Fixture:** prose-beside-underlined-headings-and-html \
    **Holds:** Markdown: a heading underlined with equals signs on lines 1 and 2, a sentence on line 4, a heading underlined with hyphens on lines 6 and 7, a sentence on line 9, and an HTML block from line 11 to line 15 holding a Python fence of one comment \
    **Snippet:**

      ````markdown
      Ferry Times
      ===========

      The ferry sails at eight.

      Winter Times
      ------------

      In winter it sails at nine.

      <div>
      ```python
      # the fog delays it
      ```
      </div>
      ````

  - **Fixture:** table-keyed-in-backticks-and-plain \
    **Holds:** a section holding a table keyed by Word whose first row's key is written in backticks and whose second row's is written plain \
    **Snippet:**

      ```markdown
      ## Words of the Heronry

      **Reference Key:** Word \
      **Required:** Meaning

      | Word | Meaning |
      |---|---|
      | `reeds` | where the heron stands |
      | nest | where the heron sleeps |
      ```
