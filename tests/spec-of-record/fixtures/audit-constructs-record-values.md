## Test Fixtures

**Records:**
  - **Fixture:** beds-holding-plantings \
    **Holds:** a file titled Beds of two sections, each declaring a record type: Planting, of Plural Name Plantings, keyed by Crop, a table of record fields of one row, Crop; and Bed, of Plural Name Beds, keyed by Bed, a table of record fields of two rows, Bed, of Values text, and Plantings, of Values a list of `§ Planting` \
    **Snippet:**

      ```markdown
      # Beds

      ## Planting

      A crop set in a bed.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Plantings \
      **Reference Key:** Crop

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Crop | true | true | | text | what is grown |

      ## Bed

      A bed of the garden.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Beds \
      **Reference Key:** Bed

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Bed | true | true | | text | the bed's name |
      | Plantings | false | false | none | a list of `§ Planting` | what grows in it |
      ```

  - **Fixture:** beds-holding-plantings-in-words \
    **Holds:** a file titled Beds of two sections, each declaring a record type: Planting, of Plural Name Plantings, keyed by Crop, a table of record fields of one row, Crop; and Bed, of Plural Name Beds, keyed by Bed, a table of record fields of two rows, Bed, of Values text, and, on line 26, Plantings, of Values a list of plantings, with no citation \
    **Snippet:**

      ```markdown
      # Beds

      ## Planting

      A crop set in a bed.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Plantings \
      **Reference Key:** Crop

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Crop | true | true | | text | what is grown |

      ## Bed

      A bed of the garden.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Beds \
      **Reference Key:** Bed

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Bed | true | true | | text | the bed's name |
      | Plantings | false | false | none | a list of plantings | what grows in it |
      ```

  - **Fixture:** beds-each-holding-a-table \
    **Holds:** a file of two sections: Bed, a record type whose Care field cites the rule of a nested construct, and Beds, two records of it, each nesting beneath its Care a Decision Table of the bed's water by its soil \
    **Snippet:**

      ```markdown
      ## Bed

      A bed of the garden.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Beds \
      **Reference Key:** Bed

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Bed | true | true | | text | the bed's name |
      | Care | false | true | | text | how it is watered, holding a construct as `specs/methodology/modeling-constructs.md § Fields § A Nested Construct` has one nested |

      ## Beds

      **Records:**
        - **Bed:** north bed \
          **Care:** watered by its soil

            **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
            **Conditions:** wet soil?

            | wet soil? | water |
            |---|---|
            | true | light |
            | false | heavy |

        - **Bed:** south bed \
          **Care:** watered by its soil

            **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
            **Conditions:** wet soil?

            | wet soil? | water |
            |---|---|
            | true | light |
            | false | heavy |
      ```

  - **Fixture:** bed-fields-required-on-conditions \
    **Holds:** a file defining Bed, a record type of three fields, their Required yes, a condition opening with once, and a condition opening with after \
    **Snippet:**

      ```markdown
      ## Bed

      A bed of the garden.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Beds \
      **Reference Key:** Bed

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Bed | true | yes | | text | the bed's name |
      | Crop | false | once planted | | text | what grows in it |
      | Yield | false | after harvest | | text | what it gave |
      ```
