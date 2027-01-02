## Test Fixtures

**Records:**
  - **Fixture:** city-list \
    **Holds:** a city list at its field's indentation and two consecutive fields lacking their hard break \
    **Snippet:**

      ```markdown
      **Region:** north
      **Cities:**
      - Kingston
      - Leeds
      ```

  - **Fixture:** first-city \
    **Holds:** a list whose first item keeps its original endings \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: blank-lines, line-endings -->
      - Kingston
        - Dock
      - Leeds
      ```

  - **Fixture:** city-example \
    **Holds:** a directive inside a literal example \
    **Snippet:**

      ```markdown
      ~~~text
      <!-- @format-specs-disable-file: line-endings -->
      ~~~
      ```

  - **Fixture:** unknown-format \
    **Holds:** an unknown rule in a file directive \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-file: mistyped -->
      # Cities
      ```

  - **Fixture:** city-endings \
    **Holds:** a file preserving line endings but missing a blank line \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-file: line-endings -->

      # Cities
      Kingston
      ```

  - **Fixture:** protected-cities \
    **Holds:** a field whose list keeps its line endings before a sibling field \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: line-endings -->

      **Cities:**
        - Leeds
        - York

      **Region:** North
      ```

  - **Fixture:** protected-sample \
    **Holds:** a field whose fenced value keeps its line endings \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: line-endings -->

      **Sample:**

        ~~~text
        Leeds
        ~~~

      **Region:** North
      ```

  - **Fixture:** protected-nested \
    **Holds:** a field with a nested block before its sibling \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: line-endings -->

      **Address:** Station

        **City:** Leeds

      **Region:** North
      ```

  - **Fixture:** protected-report \
    **Holds:** a report whose original line endings survive stamp changes \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-file: line-endings -->

      ## Settlement

      **Ending:** its own settling
      ```

  - **Fixture:** field-errors-in-example \
    **Holds:** a Markdown example containing a missing break and a misaligned field list \
    **Snippet:**

      ```markdown
      ~~~markdown
      **Region:** North
      **Cities:**
      - Leeds
      ~~~
      ```

  - **Fixture:** separated-fields \
    **Holds:** a gap between fields and missing breaks on consecutive and nonconsecutive lines \
    **Snippet:**

      ```markdown
      **City:** Leeds

      **Region:** North
      **Country:** England
      **Code:** LS
      ```

  - **Fixture:** tides-continuation \
    **Holds:** a valid follow-up with an overindented list continuation \
    **Snippet:**

      ```markdown
      # Follow-ups

      Optional work recorded under [A Follow-up](/specs/methodology/working-files/follow-up.md#a-follow-up).

      ## Low

      ### tides

      **Status:** not-started \
      **Category:** charts \
      **Location:** docs/guide.md

      More details.
      - Text
         continuation
      ```

  - **Fixture:** nested-directives \
    **Holds:** separate exclusions for a parent item and its child \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: line-endings -->
      - Kingston
        <!-- @format-specs-disable-next: tabs -->
        - Dock
        - Pier
      - Leeds
      ```

  - **Fixture:** literal-directive \
    **Holds:** a directive inside a code span across several lines \
    **Snippet:**

      ```markdown
      Intro `literal
      <!-- @format-specs-disable-next: line-endings -->
      ends`
      ```

  - **Fixture:** combined-record-errors \
    **Holds:** a missing field break and a misaligned item on the same line \
    **Snippet:**

      ```markdown
      **Records:**
      - **Name:** Ann
        **Age:** 8
      ```

  - **Fixture:** protected-record-indent \
    **Holds:** a misaligned record with only its indentation protected \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-file: list-indentation -->

      **Records:**
      - **Name:** Ann
        **Age:** 8
      ```

  - **Fixture:** protected-record-break \
    **Holds:** a misaligned record with only its field break protected \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-file: field-breaks -->

      **Records:**
      - **Name:** Ann
        **Age:** 8
      ```

  - **Fixture:** fenced-exclusions \
    **Holds:** three rules excluded throughout the file, including the Markdown example \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-file: blank-lines, field-breaks, list-indentation -->

      ~~~markdown
      # Cities
      **Region:** North
      **Cities:**
      - Leeds
      ~~~
      ```

  - **Fixture:** first-fence-only \
    **Holds:** identical examples with three rules excluded only in the first \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: blank-lines, field-breaks, list-indentation -->

      ~~~markdown
      # Cities
      **Region:** North
      **Cities:**
      - Leeds
      ~~~

      ~~~markdown
      # Cities
      **Region:** North
      **Cities:**
      - Leeds
      ~~~
      ```

  - **Fixture:** partial-fence \
    **Holds:** a protected example whose list indentation remains subject to checking \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: blank-lines, field-breaks -->

      ~~~markdown
      # Cities
      **Region:** North
      **Cities:**
      - Leeds
      ~~~
      ```

  - **Fixture:** tides-list \
    **Holds:** a follow-up body starting with two sibling items \
    **Snippet:**

      ```markdown
      - Tides
      - Boats
      ```

  - **Fixture:** checkout-text \
    **Holds:** two lines whose stored endings the test chooses \
    **Snippet:**

      ```markdown
      One
      Two
      ```

  - **Fixture:** app-comment \
    **Holds:** an application citation in a block comment and a different address in a string \
    **Snippet:**

      ```js
      /* @app-spec: docs/guide.md § The Ferry */
      const example = "@app-spec: docs/guide.md § The Lighthouse";
      ```

  - **Fixture:** canon-comment \
    **Holds:** a canon citation in a block comment and a different address in a string \
    **Snippet:**

      ```js
      /* @canon-spec: docs/guide.md § The Ferry */
      const example = "@canon-spec: docs/guide.md § The Lighthouse";
      ```

  - **Fixture:** literal-fields \
    **Holds:** field-like lines inside one multiline inline code span \
    **Snippet:**

      ```markdown
      Intro `x
      **Name:** Alex
      **Other:** word`
      ```

  - **Fixture:** literal-indent \
    **Holds:** extra spaces inside a code span continuing a list item \
    **Snippet:**

      ```markdown
      - Begin `first
         second` finish
      ```

  - **Fixture:** underlined-heading \
    **Holds:** a heading whose underline can also stand as a thematic break \
    **Snippet:**

      ```markdown
      Heading
      ---

      Body
      ```

  - **Fixture:** ambiguous-child \
    **Holds:** two keys whose ownership would change if a gap were inserted \
    **Snippet:**

      ```markdown
      **A:** B
        **C:** D
      ```

  - **Fixture:** protected-ambiguous-child \
    **Holds:** an excluded field followed by a key that a gap would make its child \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: line-endings -->

      **A:** B
        **C:** D
      ```

  - **Fixture:** python-citation-example \
    **Holds:** an apparent citation of each kind in a multiline string and a genuine comment below it \
    **Snippet:**

      ```python
      example = """
      # @canon-spec: specs/methodology/cakes.md § Frosting
      # @app-spec: specs/application/product/bird.md § Heron
      """
      # @canon-spec: specs/methodology/loaves.md § Proving
      def bake():
          pass
      ```

  - **Fixture:** line-comment-suffixes \
    **Holds:** line comments whose cited headings end like block comment delimiters \
    **Snippet:**

      ```python
      # @canon-spec: docs/guide.md § Examples -->
      # @app-spec: docs/guide.md § Examples */
      ```

  - **Fixture:** paired-comment-endings \
    **Holds:** HTML and C block comments whose addresses include the other closing delimiter \
    **Snippet:**

      ```js
      <!-- @app-spec: docs/guide.md § Examples */ -->
      /* @canon-spec: docs/guide.md § Examples --> */
      ```

  - **Fixture:** yaml-field-example \
    **Holds:** a YAML scalar that resembles two Markdown fields \
    **Snippet:**

      ```markdown
      ---
      description: |
        **Name:** a
        **Other:** b
      ---

      # Heading
      ```

  - **Fixture:** indented-field-example \
    **Holds:** literal field lines in indented code followed by a real missing gap \
    **Snippet:**

      ```markdown
          **Name:** a
          **Other:** b

      # Heading
      Text
      ```

  - **Fixture:** protected-span-keys \
    **Holds:** a protected paragraph with field-like lines in a code span \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: line-endings -->
      Intro `example
      **Name:** Alex
      **Other:** word`

      Last.
      ```

  - **Fixture:** protected-span-directive \
    **Holds:** a protected paragraph with a directive-like line in a code span \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: line-endings -->
      Intro `example
      <!-- @format-specs-disable-next: tabs -->
      word`

      Last.
      ```

  - **Fixture:** protected-field-span \
    **Holds:** a protected field whose inline code looks like another key \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: line-endings -->

      **Example:** `x
      **Name:** Alex
      **Other:** word`

      Last.
      ```

  - **Fixture:** protected-follow-up \
    **Holds:** a follow-up body with protected line endings and a normal sibling \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: line-endings -->

      First
      second

      Third
      ```

  - **Fixture:** indented-follow-up \
    **Holds:** a follow-up body that starts with indented code \
    **Snippet:**

      ```markdown
          Consider this command.
      ```

  - **Fixture:** quoted-javascript \
    **Holds:** a false application citation inside a template literal and a real comment below \
    **Snippet:**

      ```js
      const sample = `
      // @app-spec: specs/application/product/fake.md
      `;
      // @app-spec: specs/application/product/real.md
      function run() {}
      ```

  - **Fixture:** broken-javascript-tag \
    **Holds:** a quoted malformed tag and a genuine malformed comment \
    **Snippet:**

      ```js
      const sample = `
      // @app-spec specs/application/product/fake.md
      `;
      // @app-spec specs/application/product/real.md
      ```

  - **Fixture:** unclosed-css-annotation \
    **Holds:** a CSS annotation whose closing delimiter is on a later line \
    **Snippet:**

      ```css
      /* @app-spec: specs/application/product/guide.md
      More text here.
      */
      ```

  - **Fixture:** unclosed-html-annotation \
    **Holds:** an HTML annotation whose closing delimiter is on a later line \
    **Snippet:**

      ```html
      <!-- @app-spec: specs/application/product/guide.md
      More text here.
      -->
      ```

  - **Fixture:** fenced-value-moves-before \
    **Holds:** a record out of its place whose field holds a fenced value \
    **Snippet:**

      ```markdown
      **Records:**
      - **Name:** Kingston \
        **Draft:**

          ~~~text
          harbour
          ~~~

      - **Name:** Leeds
      ```

  - **Fixture:** fenced-value-moves-after \
    **Holds:** fenced-value-moves-before once corrected \
    **Snippet:**

      ```markdown
      **Records:**
        - **Name:** Kingston \
          **Draft:**

            ~~~text
            harbour
            ~~~

        - **Name:** Leeds
      ```

  - **Fixture:** item-fence-moves-before \
    **Holds:** a field's list out of its place whose first item holds a fenced block \
    **Snippet:**

      ```markdown
      **Steps:**
      - run this:

        ~~~text
        make
        ~~~

      - then that
      ```

  - **Fixture:** item-fence-moves-after \
    **Holds:** item-fence-moves-before once corrected \
    **Snippet:**

      ```markdown
      **Steps:**
        - run this:

          ~~~text
          make
          ~~~

        - then that
      ```

  - **Fixture:** short-line-before \
    **Holds:** a line of a list item's paragraph standing short of the item's text \
    **Snippet:**

      ```markdown
      - Kingston has a harbour
       and a market
      - Leeds
      ```

  - **Fixture:** short-line-after \
    **Holds:** short-line-before once corrected \
    **Snippet:**

      ```markdown
      - Kingston has a harbour
        and a market
      - Leeds
      ```

  - **Fixture:** short-nested-line-before \
    **Holds:** lines standing short of a nested item's text \
    **Snippet:**

      ```markdown
      - Kingston
        - Dock road
         runs north
      - Leeds
      ```

  - **Fixture:** short-nested-line-after \
    **Holds:** short-nested-line-before once corrected \
    **Snippet:**

      ```markdown
      - Kingston
        - Dock road
          runs north
      - Leeds
      ```

  - **Fixture:** record-field-short-before \
    **Holds:** a record's field one column short of the record's text \
    **Snippet:**

      ```markdown
      **Records:**
        - **Name:** Ann \
         **Age:** 8
      ```

  - **Fixture:** record-field-short-after \
    **Holds:** record-field-short-before once corrected \
    **Snippet:**

      ```markdown
      **Records:**
        - **Name:** Ann \
          **Age:** 8
      ```

  - **Fixture:** record-field-over-before \
    **Holds:** a record's field one column beyond the record's text \
    **Snippet:**

      ```markdown
      **Records:**
        - **Name:** Ann \
           **Age:** 8
      ```

  - **Fixture:** record-field-over-after \
    **Holds:** record-field-over-before once corrected \
    **Snippet:**

      ```markdown
      **Records:**
        - **Name:** Ann \
          **Age:** 8
      ```

  - **Fixture:** star-markers-before \
    **Holds:** bulleted items opened with an asterisk and a plus sign \
    **Snippet:**

      ```markdown
      * Kingston
      * Leeds
        + Dock
        + Quay
      ```

  - **Fixture:** star-markers-after \
    **Holds:** star-markers-before once corrected \
    **Snippet:**

      ```markdown
      - Kingston
      - Leeds
        - Dock
        - Quay
      ```

  - **Fixture:** star-record-before \
    **Holds:** a record opened with an asterisk \
    **Snippet:**

      ```markdown
      **Records:**
        * **Name:** Ann \
          **Age:** 8
      ```

  - **Fixture:** star-record-after \
    **Holds:** star-record-before once corrected \
    **Snippet:**

      ```markdown
      **Records:**
        - **Name:** Ann \
          **Age:** 8
      ```

  - **Fixture:** wide-marker-before \
    **Holds:** bulleted items with three spaces after the marker, one holding a paragraph line and a fenced block \
    **Snippet:**

      ```markdown
      -   Kingston
          has a harbour

          ~~~text
          dock
          ~~~

      -   Leeds
      ```

  - **Fixture:** wide-marker-after \
    **Holds:** wide-marker-before once corrected \
    **Snippet:**

      ```markdown
      - Kingston
        has a harbour

        ~~~text
        dock
        ~~~

      - Leeds
      ```

  - **Fixture:** numbered-wide-before \
    **Holds:** numbered items with two spaces after the mark \
    **Snippet:**

      ```markdown
      1.  Weigh the flour
          by hand
      2.  Mix
      ```

  - **Fixture:** numbered-wide-after \
    **Holds:** numbered-wide-before once corrected \
    **Snippet:**

      ```markdown
      1. Weigh the flour
         by hand
      2. Mix
      ```

  - **Fixture:** numbered-nested-wide-before \
    **Holds:** numbered items holding bulleted items, each with a wide gap after its marker \
    **Snippet:**

      ```markdown
      1.   Weigh
           -   flour
           -   salt
      2.   Mix
      ```

  - **Fixture:** numbered-nested-wide-after \
    **Holds:** numbered-nested-wide-before once corrected \
    **Snippet:**

      ```markdown
      1. Weigh
         - flour
         - salt
      2. Mix
      ```

  - **Fixture:** numbered-nested-deep-before \
    **Holds:** numbered items written with a parenthesis nested in numbered items, each with a wide gap \
    **Snippet:**

      ```markdown
      1)  Weigh
          1)  flour
              a second line
          2)  salt
      2)  Mix
      ```

  - **Fixture:** numbered-nested-deep-after \
    **Holds:** numbered-nested-deep-before once corrected \
    **Snippet:**

      ```markdown
      1) Weigh
         1) flour
            a second line
         2) salt
      2) Mix
      ```

  - **Fixture:** numbered-in-bullets-wide-before \
    **Holds:** a numbered list with wide gaps beneath a bulleted item opened with an asterisk \
    **Snippet:**

      ```markdown
      * Bread
        1.  Weigh
        2.  Mix
            well
      * Cake
      ```

  - **Fixture:** numbered-in-bullets-wide-after \
    **Holds:** numbered-in-bullets-wide-before once corrected \
    **Snippet:**

      ```markdown
      - Bread
        1. Weigh
        2. Mix
           well
      - Cake
      ```

  - **Fixture:** key-gap-before \
    **Holds:** fields with more than one space after the key \
    **Snippet:**

      ```markdown
      **Name:**   Ann \
      **Age:**  8
      ```

  - **Fixture:** key-gap-after \
    **Holds:** key-gap-before once corrected \
    **Snippet:**

      ```markdown
      **Name:** Ann \
      **Age:** 8
      ```

  - **Fixture:** fenced-value-one-out-before \
    **Holds:** a field's fenced value one column beyond its place \
    **Snippet:**

      ```markdown
      **Draft:**

         ~~~text
         harbour
         ~~~
      ```

  - **Fixture:** fenced-value-one-out-after \
    **Holds:** fenced-value-one-out-before once corrected \
    **Snippet:**

      ```markdown
      **Draft:**

        ~~~text
        harbour
        ~~~
      ```

  - **Fixture:** sources-order-before \
    **Holds:** a Sources list out of order \
    **Snippet:**

      ```markdown
      **Sources:**
        - `specs/methodology/loaves.md § Proving`
        - `specs/methodology/cakes.md § Frosting`
      ```

  - **Fixture:** sources-order-after \
    **Holds:** sources-order-before once corrected \
    **Snippet:**

      ```markdown
      **Sources:**
        - `specs/methodology/cakes.md § Frosting`
        - `specs/methodology/loaves.md § Proving`
      ```

  - **Fixture:** curly-prose-before \
    **Holds:** curly marks in prose and one in a code span \
    **Snippet:**

      ```markdown
      It’s a “good” loaf, and `it’s` stays in code.
      ```

  - **Fixture:** curly-prose-after \
    **Holds:** curly-prose-before once corrected \
    **Snippet:**

      ```markdown
      It's a "good" loaf, and `it’s` stays in code.
      ```

  - **Fixture:** address-spacing-before \
    **Holds:** a Spec of Record address with its section marks and its keyed part out of spacing \
    **Snippet:**

      ```markdown
      See `specs/methodology/cakes.md §Frosting  §  Piping [Name:rose;Size :  small]`.
      ```

  - **Fixture:** address-spacing-after \
    **Holds:** address-spacing-before once corrected \
    **Snippet:**

      ```markdown
      See `specs/methodology/cakes.md § Frosting § Piping [Name: rose; Size: small]`.
      ```

  - **Fixture:** directive-spacing-before \
    **Holds:** a formatting directive out of spacing above an item opened with an asterisk \
    **Snippet:**

      ```markdown
      <!--@format-specs-disable-next:tabs-->
      * Kingston
      ```

  - **Fixture:** directive-spacing-after \
    **Holds:** directive-spacing-before once corrected \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: tabs -->
      - Kingston
      ```

  - **Fixture:** kept-numbered-paren \
    **Holds:** numbered items written with a parenthesis, nested \
    **Snippet:**

      ```markdown
      1) Weigh
      2) Mix
         1) fold
         2) rest
      ```

  - **Fixture:** kept-numbered-mixed \
    **Holds:** numbered and bulleted items nested four deep with both marks \
    **Snippet:**

      ```markdown
      1. Weigh
         - flour
         - salt
           1. fine
           2. coarse
      2. Mix
         1) fold
         2) rest
      ```

  - **Fixture:** kept-numbered-ten \
    **Holds:** a numbered list passing ten, its last item holding a second line \
    **Snippet:**

      ```markdown
      9. Prove
      10. Bake
          until brown
      ```

  - **Fixture:** kept-numbered-from-three \
    **Holds:** a numbered list opening at three \
    **Snippet:**

      ```markdown
      3. Prove
      4. Bake
      ```

  - **Fixture:** kept-numbered-in-bullets \
    **Holds:** numbered lists beneath bulleted items \
    **Snippet:**

      ```markdown
      - Bread
        1. Weigh
        2. Mix
      - Cake
        1. Cream
      ```

  - **Fixture:** kept-algorithm-steps \
    **Holds:** an Algorithm's numbered steps in a table, a cell holding an asterisk and a plus sign \
    **Snippet:**

      ```markdown
      The steps run in order.

      | Step | Action |
      |---|---|
      | 1 | Weigh the flour |
      | 2 | Add * and + by hand |
      | 3 | Return to step 1 |
      ```

  - **Fixture:** kept-gherkin \
    **Holds:** a Gherkin scenario in a fenced block, its steps opened with an asterisk, a wide gap and a number \
    **Snippet:**

      ```markdown
      ~~~gherkin
      Scenario: A loaf is baked
        Given an oven
        * a tin
        *   a tray
         and a cloth
        1.  a numbered line
      ~~~
      ```

  - **Fixture:** kept-numbered-year \
    **Holds:** a line opening with a year and a full stop \
    **Snippet:**

      ```markdown
      2024. was a good year for loaves.
      ```

  - **Fixture:** kept-html-block \
    **Holds:** a raw HTML block holding lines written as list items out of form \
    **Snippet:**

      ```markdown
      Before.

      <details>
      <summary>More</summary>
      * Kingston
       *   Leeds
      </details>

      After.
      ```

  - **Fixture:** kept-display-math \
    **Holds:** display math holding a blank line and a line written as a list item \
    **Snippet:**

      ```markdown
      Before.

      $$
      a

      *   b
      $$

      After.
      ```

  - **Fixture:** kept-faulty-address \
    **Holds:** addresses with a fault other than spacing \
    **Snippet:**

      ```markdown
      See `specs/methodology/cakes.md § Frosting [Name]` and `two words.md §Frosting`.
      ```

  - **Fixture:** left-adjacent-lists \
    **Holds:** two lists standing together that a shared marker would join \
    **Snippet:**

      ```markdown
      - Kingston
      * Leeds
      ```

  - **Fixture:** curly-key-row \
    **Holds:** a section whose keyed table has a curly apostrophe in one key's cell \
    **Snippet:**

      ```markdown
      ## Towns

      **Reference Key:** Town

      | Town | Note |
      |---|---|
      | King’s Lynn | north |
      | Leeds | west |
      ```

  - **Fixture:** curly-cell-before \
    **Holds:** a keyed table with a curly mark in a key's cell and in another cell, and one in a cell's code span \
    **Snippet:**

      ```markdown
      **Reference Key:** Town

      | Town | Note |
      |---|---|
      | King’s Lynn | it’s “north”, and `it’s` stays in code |
      ```

  - **Fixture:** curly-cell-after \
    **Holds:** curly-cell-before once corrected \
    **Snippet:**

      ```markdown
      **Reference Key:** Town

      | Town | Note |
      |---|---|
      | King's Lynn | it's "north", and `it’s` stays in code |
      ```

  - **Fixture:** left-numbered-from-two \
    **Holds:** a numbered list opening at two beneath a paragraph and a blank line \
    **Snippet:**

      ```markdown
      Proving takes an hour.

      2. Bake
      3. Cool
      ```

  - **Fixture:** left-empty-item \
    **Holds:** an empty list item beneath a paragraph and a blank line \
    **Snippet:**

      ```markdown
      Proving takes an hour.

      -
      - Cool
      ```

  - **Fixture:** left-misspelled-directive \
    **Holds:** a formatting directive with its tag misspelled \
    **Snippet:**

      ```markdown
      <!-- @fromat-specs-disable-next: tabs -->
      * Kingston
      ```

  - **Fixture:** left-unknown-rule-directive \
    **Holds:** a formatting directive naming a rule the formatter does not have \
    **Snippet:**

      ```markdown
      <!-- @format-specs-disable-next: commas -->
      * Kingston
      ```

  - **Fixture:** left-quoted-short-line \
    **Holds:** a quote's line standing short of a list item's text \
    **Snippet:**

      ```markdown
      - Kingston
       >a quoted line
      ```

  - **Fixture:** confined-doubt \
    **Holds:** one section whose correction cannot be told to keep its reading and another with an item to correct \
    **Snippet:**

      ```markdown
      # Towns

      * Kingston

      # Notes

      - a
            **C:** D
        **E:** f
      ```

  - **Fixture:** confined-doubt-after \
    **Holds:** confined-doubt once its first section is corrected \
    **Snippet:**

      ```markdown
      # Towns

      - Kingston

      # Notes

      - a
            **C:** D
        **E:** f
      ```

  - **Fixture:** three-lines \
    **Holds:** three lines of prose in one paragraph \
    **Snippet:**

      ```markdown
      Kingston
      Leeds
      York
      ```

  - **Fixture:** canon-annotations-before \
    **Holds:** canon-spec annotations out of spacing, one with a fault beyond spacing, an app-spec annotation and one inside a string \
    **Snippet:**

      ```python
      example = """
      #@canon-spec:specs/methodology/cakes.md §Frosting
      """
      #@canon-spec:specs/methodology/cakes.md §Frosting [Name:rose]
      #   @canon-spec :  specs/methodology/loaves.md  §  Proving
      # @canon-spec: specs/methodology/cakes.md § Frosting [Name]
      #@app-spec:specs/application/product/bird.md §Heron
      def bake():
          pass
      ```

  - **Fixture:** canon-annotations-after \
    **Holds:** canon-annotations-before once its canon-spec annotations are spaced \
    **Snippet:**

      ```python
      example = """
      #@canon-spec:specs/methodology/cakes.md §Frosting
      """
      # @canon-spec: specs/methodology/cakes.md § Frosting [Name: rose]
      # @canon-spec: specs/methodology/loaves.md § Proving
      # @canon-spec: specs/methodology/cakes.md § Frosting [Name]
      #@app-spec:specs/application/product/bird.md §Heron
      def bake():
          pass
      ```

  - **Fixture:** address-spellings \
    **Holds:** one Spec of Record address in the canon's spacing, then the same address in four other spacings \
    **Snippet:**

      ```text
      specs/methodology/cakes.md § Frosting § Piping [Name: rose; Size: small]
      specs/methodology/cakes.md §Frosting§Piping [Name:rose;Size:small]
      specs/methodology/cakes.md  §  Frosting  §  Piping  [ Name : rose ; Size : small ]
      specs/methodology/cakes.md § Frosting §Piping[Name: rose;Size: small]
      specs/methodology/cakes.md §Frosting § Piping [Name:  rose;  Size:  small]
      ```

  - **Fixture:** annotation-spellings \
    **Holds:** one canon-spec annotation in the canon's spacing, then the same annotation in three other spacings \
    **Snippet:**

      ```text
      # @canon-spec: specs/methodology/cakes.md § Frosting
      #@canon-spec:specs/methodology/cakes.md §Frosting
      #   @canon-spec :  specs/methodology/cakes.md  §  Frosting
      ## @canon-spec:specs/methodology/cakes.md § Frosting
      ```

  - **Fixture:** log-less-design \
    **Holds:** a design document's last section ending on its final line, with no log \
    **Snippet:**

      ```markdown
      # Design: sample

      ## Out of Scope

      Nothing.
      ```

  - **Fixture:** kept-quoted-continuation \
    **Holds:** a list item whose later lines, four spaces beyond its text, quote a list item and a heading \
    **Snippet:**

      ```markdown
      - quoted:
            - a list
            # a heading
      - next
      ```

  - **Fixture:** report-item-message \
    **Holds:** a finding's message holding a plain second line, a quoted list item, a quoted heading and, after a blank line, an indented line \
    **Snippet:**

      ```text
      The check found this:
      in one file
      - a quoted item
      # a quoted heading

          kept as code
      ```
