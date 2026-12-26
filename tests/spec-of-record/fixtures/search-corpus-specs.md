## Test Fixtures

**Records:**
  - **Fixture:** forms-spec \
    **Holds:** a Markdown file titled Forms that cites `specs/target.md` in many forms, plain, with a doubled space, broken across two lines, carrying a link, of a keyed part, and bare in a fenced block, and mentions it once outside any code span. It holds a tilde fence, a fence indented in a list item, a fence nested in a longer one that holds a same-file citation, a heading path standing twice with a record under each, one term in several written forms and by its other names LE and journal line, and the word quillwort in running text, a keyed table, an unkeyed table, records, a fenced block, an indented code block and a heading. A row of the keyed table has an escaped pipe in its key and cites the section Table. Two of the records share one key, and another's key stands in a code span \
    **Snippet:**

      `````markdown
      # Forms

      ## Citations

      A plain citation: `specs/target.md § Target`.

      A citation with a doubled space: `specs/target.md §  Target`.

      A citation broken across lines: `specs/target.md §
      Target`.

      A citation carrying its link: [`specs/target.md § Target`](/specs/target.md#target).

      A citation of a part of it: `specs/target.md § Target [Name: first-record]`.

      A mention that is no citation: `Target`, and the words specs/target.md § Target outside any code span.

      ## Fences

      ~~~text
      ## Not A Heading In Tildes
      `specs/target.md § Target`
      ~~~

      - An item.

        ```text
        ## Not A Heading In An Item
        ```

      ````markdown
      ## Not A Heading In The Outer Fence

      ```text
      inner
      ```

      ## Still Not A Heading

      A same-file citation of the block's own file: `§ Still Not A Heading`.
      ````

      ```text
      The span: `specs/target.md § Target`
      Do the work as specs/target.md § Target § Child sets it, then stop.
      ```

      ```python
      # @canon-spec specs/target.md § Target
      ```

      ## After The Fences

      A citation after every fenced block, placed at its own line: `specs/target.md § Table`.

      ## Twice

      The first section of this path.

      The keeper of the northern lighthouse trims the lamp wick each evening before dusk falls, as `specs/forms.md § Terms` words it.

      **Records:**
        - **Name:** lamp-first \
          **Holds:** the wick trimmed at dusk

      ## Twice

      The second section of this path.

      The ferry across the estuary carries no more than forty passengers when the spring tide is running, as `specs/forms.md § Terms` words it.

      **Records:**
        - **Name:** lamp-second \
          **Holds:** the ferry's forty passengers

      ## Terms

      The function append_entry posts one line.

      The flag --append-entry does the same.

      The class AppendEntry wraps it.

      They were appending entries all day.

      Nothing here appends an unrelated thing to an entry.

      A phrase broken across two lines: the clerk will append
      entry after entry to the book.

      The LE is posted once, and so is each journal line.

      ## Where A Place Stands

      Running text holding the word quillwort.

      **Reference Key:** Form

      | Form | Holds |
      |---|---|
      | plain | a tabled quillwort |
      | cited\|row | `specs/target.md § Table` |

      | Unkeyed | Holds |
      |---|---|
      | a row | an unkeyed quillwort |

      **Records:**
        - **Name:** a-record \
          **Holds:** a recorded quillwort

        - **Name:** a-record \
          **Holds:** a second quillwort under the same key

        - **Name:** `coded-record` \
          **Holds:** a quillwort under a key held in a code span

      ```text
      A fenced line holding quillwort.
      ```

          An indented code block's line holding quillwort.

      ### A Heading Holding Quillwort

      The last of them, in running text again: quillwort.
      `````

  - **Fixture:** target-spec \
    **Holds:** a Markdown file titled Target File holding text before its first section, a section Target whose text uses the term ledger entry, with two records and a child section, and a section Table with a named table of two states \
    **Snippet:**

      ```markdown
      # Target File

      Text before the first section.

      ## Target

      The target section's own text. A ledger entry is posted once.

      **Records:**
        - **Name:** first-record \
          **Holds:** the first record

        - **Name:** second-record \
          **Holds:** the second record

      ### Child

      The child section's text.

      ## Table

      **Table Name:** States

      | State | Means |
      |---|---|
      | open | it is open |
      | closed | it is closed |
      ```

  - **Fixture:** promise-product-file \
    **Holds:** a Markdown file whose front matter names `specs/target.md` under `technical-specs`, with one section saying each posting is written exactly one time \
    **Snippet:**

      ```markdown
      ---
      technical-specs:
        - specs/target.md
      ---

      # Promise

      ## What Is Promised

      Each posting is written exactly one time.
      ```

  - **Fixture:** ledger-glossary \
    **Holds:** a glossary table of one term, ledger entry, with the abbreviation LE and the other name journal line \
    **Snippet:**

      ```markdown
      ## Glossary

      | Term | Abbreviation | Definition |
      |---|---|---|
      | Ledger entry | LE | A posted line of the ledger. Also called journal line. |
      ```

  - **Fixture:** kiln-spec \
    **Holds:** a Markdown file titled Kiln of five sections: Firing, an Algorithm of two steps; Loading, a DAG of one task; Kiln Door, a State Machine of one state and one transition giving no Name; Glazes, a table keyed by its last column, Code, one of its two codes in backticks, and a table named Clays declaring no key; and Truths, a table keyed by `a` and `b` and a table keyed by `a`, both holding a row whose `a` is `true` \
    **Snippet:**

      ```markdown
      # Kiln

      ## Firing

      How a load is fired.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Accepts:** the load \
      **Returns:** the fired load

      | Step | Action |
      |---|---|
      | 1 | Heat the kiln |
      | 2 | Return the load |

      ## Loading

      How the kiln is loaded.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG`

      | Task | Work | Depends On |
      |---|---|---|
      | stack-shelves | Stack the shelves | none |

      ## Kiln Door

      How the kiln's door stands.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Entity:** the door

      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | Shut | The door is shut. | true | false |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | Shut | Shut | a knock |

      ## Glazes

      **Reference Key:** Code

      | Finish | Code |
      |---|---|
      | matte | `G1` |
      | gloss | G2 |

      **Table Name:** Clays

      | Clay | Heat |
      |---|---|
      | red | low |

      ## Truths

      **Reference Key:** `a`, `b`

      | `a` | `b` | Both |
      |---|---|---|
      | `true` | `true` | `true` |

      **Reference Key:** `a`

      | `a` | Neither |
      |---|---|
      | `true` | `false` |
      ```
