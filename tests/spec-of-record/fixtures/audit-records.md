## Test Fixtures

**Records:**
  - **Fixture:** index-of-a-harbor-dues-guide \
    **Holds:** an index of the specifications titled The Harbor Dues Guide, a table of one row naming a file `dues.md` \
    **Snippet:**

      ```markdown
      # The Harbor Dues Guide

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `dues.md` | What a boat pays the harbor |
      ```

  - **Fixture:** dues-with-open-questions-last \
    **Holds:** a Markdown file on harbor dues of two top-level sections, Nightly Dues, of one sentence, and last Open Questions, holding one record named Winter Rate with a Name, an Open Question, a Provisional Answer and an Impacts referring to the section Nightly Dues \
    **Snippet:**

      ```markdown
      # Dues

      ## Nightly Dues

      A visiting boat pays its dues by the night.

      ## Open Questions

      **Records:**
        - **Name:** Winter Rate \
          **Open Question:** Does a boat pay less in winter? \
          **Provisional Answer:** A boat pays the same each night of the year. \
          **Impacts:** the nightly dues, `§ Nightly Dues`
      ```

  - **Fixture:** dues-with-open-questions-first \
    **Holds:** a Markdown file on harbor dues of two top-level sections, Open Questions, holding one record named Winter Rate with a Name, an Open Question, a Provisional Answer and an Impacts referring to the section Nightly Dues, and after it Nightly Dues, of one sentence \
    **Snippet:**

      ```markdown
      # Dues

      ## Open Questions

      **Records:**
        - **Name:** Winter Rate \
          **Open Question:** Does a boat pay less in winter? \
          **Provisional Answer:** A boat pays the same each night of the year. \
          **Impacts:** the nightly dues, `§ Nightly Dues`

      ## Nightly Dues

      A visiting boat pays its dues by the night.
      ```

  - **Fixture:** dues-with-an-open-question-of-no-impacts \
    **Holds:** a Markdown file on harbor dues of two top-level sections, Nightly Dues, of one sentence, and last Open Questions, holding one record named Winter Rate with a Name, an Open Question and a Provisional Answer and no Impacts \
    **Snippet:**

      ```markdown
      # Dues

      ## Nightly Dues

      A visiting boat pays its dues by the night.

      ## Open Questions

      **Records:**
        - **Name:** Winter Rate \
          **Open Question:** Does a boat pay less in winter? \
          **Provisional Answer:** A boat pays the same each night of the year.
      ```

  - **Fixture:** dues-with-moorings-let \
    **Holds:** a Markdown file on harbor dues of one section, Moorings Let, holding a Records field and one record with a Name \
    **Snippet:**

      ```markdown
      # Dues

      ## Moorings Let

      **Records:**
        - **Name:** North Buoy
      ```

  - **Fixture:** dues-with-a-tide-height \
    **Holds:** a Markdown file on harbor dues of one section, Nightly Dues, holding a sentence and a field at the margin keyed Tide Height \
    **Snippet:**

      ```markdown
      # Dues

      ## Nightly Dues

      A visiting boat pays its dues by the night.

      **Tide Height:** two metres
      ```

  - **Fixture:** dues-with-a-caption \
    **Holds:** a Markdown file on harbor dues of one section, Nightly Dues, holding a sentence and a field at the margin keyed Caption, and no diagram \
    **Snippet:**

      ```markdown
      # Dues

      ## Nightly Dues

      A visiting boat pays its dues by the night.

      **Caption:** The dues a boat pays each night.
      ```

  - **Fixture:** quay-height \
    **Holds:** a numeric fact giving the quay height \
    **Snippet:**

      ```markdown
      ## Facts

      **Records:**
        - **Name:** height \
          **Type:** number \
          **Means:** the height of the quay in meters
      ```

  - **Fixture:** quay-height-without-type \
    **Holds:** a fact giving the quay height, with no Type field \
    **Snippet:**

      ```markdown
      ## Facts

      **Records:**
        - **Name:** height \
          **Means:** the height of the quay in meters
      ```

  - **Fixture:** harbor-chart-standard \
    **Holds:** an External Reference giving its Title, Harbor Chart Format, for publishing quay heights under version 1.0 of HarborChart \
    **Snippet:**

      ```markdown
      ## External References

      **Records:**
        - **Name:** HarborChart \
          **Title:** Harbor Chart Format \
          **Version:** 1.0 \
          **URL:** `https://example.org/harbor-chart/1.0` \
          **Access:** free \
          **Relation:** adopts \
          **Covers:** publishing quay heights
      ```

  - **Fixture:** mooring-field-defaults \
    **Holds:** a mooring declaration of two required fields, two required `where occupied` and two optional: one of each pair, Boat, Owner and Flag, gives `none` as its default, and the other, Berth, Arrival and Note, an empty one \
    **Snippet:**

      ```markdown
      ## Mooring

      A berth in the harbor.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Moorings \
      **Reference Key:** Berth

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Berth | true | true | | text | the berth |
      | Boat | false | true | none | text | the boat |
      | Owner | false | where occupied | none | text | the owner |
      | Note | false | false | | text | a note |
      | Flag | false | false | none | text | the flag |
      | Arrival | false | where occupied | | text | the arrival |
      ```

  - **Fixture:** harbor-chart-standard-without-title \
    **Holds:** an External Reference for publishing quay heights under version 1.0 of HarborChart, with the Title field omitted \
    **Snippet:**

      ```markdown
      ## External References

      **Records:**
        - **Name:** HarborChart \
          **Version:** 1.0 \
          **URL:** `https://example.org/harbor-chart/1.0` \
          **Access:** free \
          **Relation:** adopts \
          **Covers:** publishing quay heights
      ```

  - **Fixture:** mooring-type-titled-with-the \
    **Holds:** a declaration of a record type of one field, Berth, Plural Name Moorings, in a section titled The Mooring \
    **Snippet:**

      ```markdown
      ## The Mooring

      A berth in the harbor.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Moorings \
      **Reference Key:** Berth

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Berth | true | true | | text | the berth |
      ```

  - **Fixture:** guest-mooring-in-a-block-without-its-berth \
    **Holds:** a file declaring a record type Mooring keyed by Berth, then a fenced Markdown block declaring a type Guest Mooring that extends Mooring and adds the field Guest, and holding a Guest Moorings section of one record, which gives a Guest and no Berth \
    **Snippet:**

      ````markdown
      ## Mooring

      A berth in the harbor.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Moorings \
      **Reference Key:** Berth

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Berth | true | true | | text | the berth |

      ```markdown
      ## Guest Mooring

      A berth let to a guest.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Extends:** `specs/dues.md § Mooring` \
      **Plural Name:** Guest Moorings

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Guest | false | true | | text | the guest |

      ## Guest Moorings

      **Records:**
        - **Guest:** the harbor master
      ```
      ````

  - **Fixture:** mooring-type-with-records-in-a-block \
    **Holds:** a file declaring a record type Mooring keyed by Berth, then a fenced Markdown block that declares no type and holds a Moorings section of one record giving a Berth \
    **Snippet:**

      ````markdown
      ## Mooring

      A berth in the harbor.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Moorings \
      **Reference Key:** Berth

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Berth | true | true | | text | the berth |

      ```markdown
      ## Moorings

      **Records:**
        - **Berth:** North
      ```
      ````
