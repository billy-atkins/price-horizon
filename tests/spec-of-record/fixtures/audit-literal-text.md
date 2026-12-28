## Test Fixtures

**Records:**
  - **Fixture:** literal-text-in-single-backticks \
    **Holds:** a Markdown file on a bakery with one-backtick literal text and a section's Spec of Record address, two keyed Spec of Record addresses whose values contain runs of one or two backticks, and fenced and indented code containing double backticks \
    **Snippet:**

      ````markdown
      # The Bakery

      The oven is set to `200` degrees, as `specs/bakery.md § Ovens` says.

      The rye label is ``specs/bakery.md § Loaves [Name: `Rye`]``.

      The oven label is ```specs/bakery.md § Ovens [Name: `Deck`; Mark: rye``spelt]```.

      ```text
      a label reads ``rye``
      ```

      Each label is printed as:

          ``spelt``
      ````

  - **Fixture:** literal-text-in-double-backticks \
    **Holds:** a Markdown file on a bakery whose second paragraph holds a code span of two backticks holding no backtick \
    **Snippet:**

      ```markdown
      # The Bakery

      Each loaf is weighed.

      The oven is set to ``200`` degrees.
      ```

  - **Fixture:** literal-text-citation-in-double-backticks \
    **Holds:** a Markdown file on a bakery whose second paragraph holds a section's Spec of Record address in two backticks, its text holding no backtick \
    **Snippet:**

      ```markdown
      # The Bakery

      Each loaf is weighed.

      The ovens are set as ``specs/bakery.md § Ovens`` says.
      ```

  - **Fixture:** literal-citation-heading \
    **Holds:** a Markdown file on a bakery with the Spec of Record address holding a backtick in its heading title \
    **Snippet:**

      ```markdown
      # The Bakery

      Each loaf is weighed.

      The label is ``specs/bakery.md § The `Rye` Loaf``.
      ```

  - **Fixture:** literal-citation-key-name \
    **Holds:** a Markdown file on a bakery with the Spec of Record address holding a backtick in a key name \
    **Snippet:**

      ```markdown
      # The Bakery

      Each loaf is weighed.

      The label is ``specs/bakery.md § Loaves [Na`me: rye]``.
      ```

  - **Fixture:** literal-citation-heading-and-value \
    **Holds:** a Markdown file on a bakery with the Spec of Record address holding backticks in its heading title and in a key value \
    **Snippet:**

      ```markdown
      # The Bakery

      Each loaf is weighed.

      The label is ``specs/bakery.md § The `Rye` Loaf [Name: `rye`]``.
      ```

  - **Fixture:** literal-citation-wrapped-key-value \
    **Holds:** a bakery Spec of Record address split before its selector, with two backticks around a span whose key value contains a single backtick run \
    **Snippet:**

      ````markdown
      # The Bakery

      The rye label is ``specs/bakery.md § Loaves
      [Name: `Rye`]``.
      ````

  - **Fixture:** literal-citation-wrapped-excess-width \
    **Holds:** a bakery Spec of Record address split before its selector, with three backticks around a span whose key value contains a single backtick run \
    **Snippet:**

      ````markdown
      # The Bakery

      The rye label is ```specs/bakery.md § Loaves
      [Name: `Rye`]```.
      ````

  - **Fixture:** literal-citation-excess-width \
    **Holds:** a Markdown file on a bakery with the Spec of Record address in three backticks around a key value whose longest run has one backtick \
    **Snippet:**

      ````markdown
      # The Bakery

      Each loaf is weighed.

      The label is ```specs/bakery.md § Loaves [Name: `rye`]```.
      ````

  - **Fixture:** literal-citation-narrow-key-value \
    **Holds:** a bakery Spec of Record address with two consecutive backticks in its selected Name and one backtick at each end \
    **Snippet:**

      ```markdown
      # The Bakery

      The label is `specs/bakery.md § Loaves [Name: rye``spelt]`.
      ```

  - **Fixture:** literal-citation-narrow-heading \
    **Holds:** a bakery Spec of Record address with two consecutive backticks in its heading and one backtick at each end \
    **Snippet:**

      ```markdown
      # The Bakery

      The label is `specs/bakery.md § Rye``Loaf`.
      ```

  - **Fixture:** literal-citation-wrapped-target \
    **Holds:** a harbor file referring to its Berths table across two lines, selecting the East row and then an absent West row \
    **Snippet:**

      ```markdown
      # The Harbor

      Check `specs/moorings.md § Berths
      [Name: East]` for the first berth.

      Check `specs/moorings.md § Berths
      [Name: West]` for the second berth.

      ## Berths

      **Reference Key:** Name

      | Name | Depth |
      |---|---|
      | East | Four metres |
      ```
