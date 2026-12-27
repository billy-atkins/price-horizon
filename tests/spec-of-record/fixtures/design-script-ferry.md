## Test Fixtures

**Records:**
  - **Fixture:** island-guide \
    **Holds:** a guide to an island: a line saying a visitor arrives by water, a section The Ferry naming the north quay the ferry leaves from, and a section The Lighthouse placing the lighthouse at the western point and naming its keeper \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the north quay.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk.
      ```

  - **Fixture:** island-guide-its-ferry-line-wrapped \
    **Holds:** a guide to an island, its section The Ferry naming the north quay in a sentence broken over two lines, and a section The Lighthouse naming its keeper \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves
      from the north quay.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk.
      ```

  - **Fixture:** ferry-diagnosis \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment: one Flaw citing a finding of an adversarial review's report, one Root Cause the Flaw names, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** true \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.

      ## Scope

      **Question:** Is the scope too narrow or too wide? \
      **Answer:** Too narrow: it left the seasons out.
      ```

  - **Fixture:** island-guide-with-new-timetable \
    **Holds:** the island guide with a revised timetable in the ferry section \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      A revised timetable.

      The ferry leaves from the north quay.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk.
      ```

  - **Fixture:** island-guide-with-winter-crossing \
    **Holds:** a guide to an island: a line saying a visitor arrives by water, and a section The Ferry naming the north quay and holding a table of one crossing, winter \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the north quay.

      **Reference Key:** Name \
      **Required:** Crossing

      | Name | Crossing |
      |---|---|
      | winter | north quay |
      ```

  - **Fixture:** island-guide-with-backticked-crossing \
    **Holds:** a guide's section The Ferry alone, holding only a table whose one crossing is named `winter` in backticks \
    **Snippet:**

      ```markdown
      ## The Ferry

      **Reference Key:** Name \
      **Required:** Crossing

      | Name | Crossing |
      |---|---|
      | `winter` | north quay |
      ```

  - **Fixture:** island-guide-with-south-pier \
    **Holds:** the island guide with the ferry departing from the south pier, the same length as the original north quay \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the south pier.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk.
      ```

  - **Fixture:** island-guide-with-bench \
    **Holds:** the guide with a bench at the quay and the same departure point \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the north quay. A bench stands beside the gate.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk.
      ```

  - **Fixture:** island-guide-with-lighthouse-crossing \
    **Holds:** the same ferry section, with a winter crossing time given under The Lighthouse \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the north quay.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk. In winter the ferry leaves at dusk.
      ```

  - **Fixture:** island-guide-with-noon-crossing \
    **Holds:** the ferry section with a daily departure time \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the north quay every day at noon.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk.
      ```

  - **Fixture:** island-guide-with-weekday-crossing \
    **Holds:** the ferry section with a weekday departure at the same hour \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the north quay on weekdays at noon.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk.
      ```

  - **Fixture:** island-guide-with-hour-alone \
    **Holds:** the ferry section with a departure hour alone \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the north quay at noon.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk.
      ```
