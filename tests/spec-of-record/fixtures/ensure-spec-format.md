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
