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

  - **Fixture:** fence-marks-continuing-a-paragraph \
    **Holds:** a Markdown file of a paragraph on lines 1 to 3, its second line a run of three backticks and its third a hash and two words, each indented four columns, and a heading, The Harbor Wall, on line 5 \
    **Snippet:**

      ````markdown
      The tide turns twice a day,
          ```
          # and never

      ## The Harbor Wall
      ````

  - **Fixture:** stray-backtick-above-spans \
    **Holds:** a Markdown file whose first line holds one backtick that opens no code span, whose third line holds the spans `reeds` and `nest`, whose fifth to seventh lines are a fenced block, and whose ninth line holds the span `heron` \
    **Snippet:**

      ````markdown
      The mark ` is written alone.

      The `reeds` stand by the `nest`, and a mark ` stands alone here too.

      ```text
      held
      ```

      The `heron` waits.
      ````

  - **Fixture:** typescript-commented-throughout \
    **Holds:** a Markdown file of one TypeScript block, a line comment, `the tide in meters`, opening it on line 2, code on line 3 followed by the comment `at noon`, and a block comment, `the wall holds`, on line 4 \
    **Snippet:**

      ````markdown
      ```typescript
      // the tide in meters
      const tide = 3; // at noon
      /* the wall holds */
      ```
      ````

  - **Fixture:** annotations-of-each-reach \
    **Holds:** a Python module whose annotations stand over the module on line 1, over a function on line 5, over a statement in that function's body on line 7, over an entry of the table DEPTHS on line 12, over the constant WALL on line 16 and over a bare call on line 19 \
    **Snippet:**

      ```python
      # @canon-spec: specs/tides.md § Tides
      import harbor


      # @canon-spec: specs/tides.md § Tides
      def tide():
          # @canon-spec: specs/tides.md § Tides
          return harbor.depth()


      DEPTHS = {
          # @canon-spec: specs/tides.md § Tides
          "spring": 9,
      }

      # @canon-spec: specs/tides.md § Tides
      WALL = 4

      # @canon-spec: specs/tides.md § Tides
      harbor.open()


      def last():
          return 0
      ```

  - **Fixture:** two-classes-with-a-method-post \
    **Holds:** a Python module of two classes, Ledger and Bell, each with a method post, on lines 2 and 3 and on lines 7 and 8, the first calling count, on lines 11 and 12, and the second calling ring, on lines 15 and 16 \
    **Snippet:**

      ```python
      class Ledger:
          def post(self):
              return count()


      class Bell:
          def post(self):
              return ring()


      def count():
          return 1


      def ring():
          return 2
      ```
