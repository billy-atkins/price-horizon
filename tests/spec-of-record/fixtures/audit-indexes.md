## Test Fixtures

**Records:**
  - **Fixture:** index-including-the-bread-workflow \
    **Holds:** an index titled Bread Specifications, a table of one row naming a file `methodology/design-workflow/design-refactor-refine.md` \
    **Snippet:**

      ```markdown
      # Bread Specifications

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `methodology/design-workflow/design-refactor-refine.md` | The bread workflow and its check roles |
      ```

  - **Fixture:** index-of-a-harbor-guide \
    **Holds:** an index of the specifications titled The Harbor Guide, a table of two rows naming a file `moorings.md` and a folder `fees/` \
    **Snippet:**

      ```markdown
      # The Harbor Guide

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `moorings.md` | Where a boat may lie |
      | `fees/` | What a boat pays |
      ```

  - **Fixture:** index-of-the-harbor-fees \
    **Holds:** an index titled Fees, a table of one row naming a file `nightly.md` \
    **Snippet:**

      ```markdown
      # Fees

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `nightly.md` | What a visiting boat pays by the night |
      ```

  - **Fixture:** harbor-nightly-fees \
    **Holds:** a Markdown file on a harbor's nightly fees of a title and one sentence \
    **Snippet:**

      ```markdown
      # Nightly Fees

      A visiting boat pays by the night.
      ```

  - **Fixture:** harbor-fee-rates \
    **Holds:** a YAML file of one rate, the fee of a night \
    **Snippet:**

      ```yaml
      night: 12
      ```

  - **Fixture:** index-of-the-harbor-fees-and-their-rates \
    **Holds:** an index titled Fees, a table of two rows naming a file `nightly.md` and a file that is no Markdown, `rates.yaml` \
    **Snippet:**

      ```markdown
      # Fees

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `nightly.md` | What a visiting boat pays by the night |
      | `rates.yaml` | Each fee's rate |
      ```

  - **Fixture:** harbor-fee-index-repeated-entry \
    **Holds:** a Fees index naming `nightly.md` twice, with the second description cell empty and a fenced example outside the table \
    **Snippet:**

      ````markdown
      # Fees

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `nightly.md` | The daily schedule |
      | `nightly.md` | |

      ```markdown
      | `example.md` | Example |
      ```
      ````

  - **Fixture:** harbor-fee-index-different-subject \
    **Holds:** a Fees index with one entry naming `nightly.md` and describing a ferry schedule \
    **Snippet:**

      ```markdown
      # Fees

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `nightly.md` | The ferry schedule |
      ```
