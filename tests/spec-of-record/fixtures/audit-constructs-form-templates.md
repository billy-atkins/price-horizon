## Test Fixtures

**Records:**
  - **Fixture:** bed-plan-with-placeholders \
    **Holds:** a file titled Bed Plan of one section, {Decision}, opening with a placeholder sentence and declaring on line 7 a Decision Table whose Conditions field names {condition}, and, on line 10, a table headed {condition} and {outcome} of one row of placeholders, `...` and `...` \
    **Snippet:**

      ```markdown
      # Bed Plan

      ## {Decision}

      {What the table decides for a bed.}

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** {condition}

      | {condition} | {outcome} |
      |---|---|
      | ... | ... |
      ```
