## Test Fixtures

**Records:**
  - **Fixture:** tide-reading-checks \
    **Holds:** a tide guide's Specification Reading Checks table of two checks reading `documentation`, Finished style and Ordinals and counts, each enforcing the guide's section Tide Style \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Finished style | `documentation` | `docs/style.md § Tide Style` |
      | Ordinals and counts | `documentation` | `docs/style.md § Tide Style` |
      ```

  - **Fixture:** tide-reading-checks-style-alone \
    **Holds:** a Specification Reading Checks table of one check, Finished style, reading `documentation` \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Finished style | `documentation` | `docs/style.md § Tide Style` |
      ```

  - **Fixture:** tide-style-method \
    **Holds:** the method of the check Finished style, of one sentence \
    **Snippet:**

      ```markdown
      ## Finished Style

      Read each unit for a sentence that reads as a draft.
      ```

  - **Fixture:** tide-style-method-revised \
    **Holds:** a method for Finished style of two sentences: one on a sentence that reads as a draft and one on a sentence that hedges \
    **Snippet:**

      ```markdown
      ## Finished Style

      Read each unit for a sentence that reads as a draft. A sentence that hedges is a finding too.
      ```

  - **Fixture:** tide-limits \
    **Holds:** the table of the limits of a share, its working limit 400,000 tokens \
    **Snippet:**

      ```markdown
      ## An Audit Assignment

      ### The Limits of a Share

      | Name | Figure | Value | Basis | Why |
      |---|---|---|---|---|
      | `W` | Working limit | 400,000 tokens | set for the test | the most one reader uses |
      | `k` | Work per token read | 1.5 | set for the test | the work each token read costs |
      | `N` | Readers at once | 4 | set for the test | the readers started together |
      ```

  - **Fixture:** tide-limits-of-a-small-share \
    **Holds:** a table of the limits of a share, with a working limit of 1,000 tokens \
    **Snippet:**

      ```markdown
      ## An Audit Assignment

      ### The Limits of a Share

      | Name | Figure | Value | Basis | Why |
      |---|---|---|---|---|
      | `W` | Working limit | 1,000 tokens | set for the test | the most one reader uses |
      | `k` | Work per token read | 1.5 | set for the test | the work each token read costs |
      | `N` | Readers at once | 4 | set for the test | the readers started together |
      ```

  - **Fixture:** tide-style \
    **Holds:** the tide guide's rule of style, the section Tide Style of one sentence \
    **Snippet:**

      ```markdown
      ## Tide Style

      A tide table gives each time in the harbor's own time.
      ```

  - **Fixture:** tide-style-revised \
    **Holds:** a rule of style for tide tables of two sentences: times in the harbor's own time and heights in meters \
    **Snippet:**

      ```markdown
      ## Tide Style

      A tide table gives each time in the harbor's own time. It gives each height in meters.
      ```

  - **Fixture:** tide-guide \
    **Holds:** a tide guide of two sections, Spring Tides and Neap Tides, each a paragraph of many sentences, the second counting three boats \
    **Snippet:**

      ```markdown
      ## Spring Tides

      A spring tide follows the new moon and the full moon. The water rises higher and falls lower than on any other day of the month, so the slipway floods at high water and the outer bank dries at low water. A boat leaving the inner harbor waits for the flood, and a boat on the outer moorings checks its chain before the ebb. The harbor office posts the times of high water and low water each morning on the board beside the slipway.

      ## Neap Tides

      A neap tide follows each quarter moon, and the harbor keeps three boats afloat through it. It is a quiet tide. The water rises less and falls less than on any other day of the month, so the slipway stays dry at high water and the outer bank stays covered at low water. A boat on the inner moorings can leave at any state of the tide, and a deep keel still clears the bar. The harbor office posts the times of high water and low water each morning on the board beside the slipway.
      ```

  - **Fixture:** tide-guide-neaps-changed \
    **Holds:** a tide guide of two sections, Spring Tides and Neap Tides, each a paragraph of many sentences, the second counting three boats and closing with a sentence on the ferry \
    **Snippet:**

      ```markdown
      ## Spring Tides

      A spring tide follows the new moon and the full moon. The water rises higher and falls lower than on any other day of the month, so the slipway floods at high water and the outer bank dries at low water. A boat leaving the inner harbor waits for the flood, and a boat on the outer moorings checks its chain before the ebb. The harbor office posts the times of high water and low water each morning on the board beside the slipway.

      ## Neap Tides

      A neap tide follows each quarter moon, and the harbor keeps three boats afloat through it. It is a quiet tide. The water rises less and falls less than on any other day of the month, so the slipway stays dry at high water and the outer bank stays covered at low water. A boat on the inner moorings can leave at any state of the tide, and a deep keel still clears the bar. The harbor office posts the times of high water and low water each morning on the board beside the slipway. The ferry runs at every tide.
      ```

  - **Fixture:** tide-reading-checks-of-pairs \
    **Holds:** a Specification Reading Checks table of two checks, Directory summary currency and Whether the home holds the fact, each reading `canon-specs`, `application-specs`, `documentation` and `other` \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Directory summary currency | `canon-specs`, `application-specs`, `documentation`, `other` | `docs/style.md § Tide Style` |
      | Whether the home holds the fact | `canon-specs`, `application-specs`, `documentation`, `other` | `docs/style.md § Tide Style` |
      ```

  - **Fixture:** tide-notes-citing \
    **Holds:** harbor notes whose one paragraph cites the rule of style by its section, the tide guide as a whole file and the follow-ups file, and whose table of checks cites the rule of style in its Enforces column \
    **Snippet:**

      ```markdown
      ## Notes

      Each time is the harbor's own, as `docs/style.md § Tide Style` has it. A neap tide follows each quarter moon, as `docs/tides.md` has it, and the work left stands in `.ai/follow-ups.md`.

      ## Checks

      | Check | Enforces |
      |---|---|
      | Times | `docs/style.md § Tide Style` |
      ```

  - **Fixture:** tide-notes-citing-lower \
    **Holds:** the harbor notes citing the rule of style, their paragraph standing two lines lower under a comment line \
    **Snippet:**

      ```markdown
      <!-- kept by the harbor office -->

      ## Notes

      Each time is the harbor's own, as `docs/style.md § Tide Style` has it. A neap tide follows each quarter moon, as `docs/tides.md` has it, and the work left stands in `.ai/follow-ups.md`.

      ## Checks

      | Check | Enforces |
      |---|---|
      | Times | `docs/style.md § Tide Style` |
      ```

  - **Fixture:** tide-follow-ups \
    **Holds:** a follow-ups file holding no follow-up \
    **Snippet:**

      ```markdown
      # Follow-ups

      None stands.
      ```

  - **Fixture:** tide-product-harbor \
    **Holds:** a file of the specs folder, of one section, on where the harbor posts its tides \
    **Snippet:**

      ```markdown
      ## Harbor

      The harbor office posts the tides on the board beside the slipway.
      ```

  - **Fixture:** tide-product-overview \
    **Holds:** the overview of the specs' harbor folder, of two sections, Posting and Moorings, the first saying where the harbor posts its tides \
    **Snippet:**

      ```markdown
      ## Posting

      The harbor office posts the tides on the board beside the slipway.

      ## Moorings

      A boat on the inner moorings leaves at any state of the tide.
      ```

  - **Fixture:** tide-product-overview-posting-changed \
    **Holds:** the overview of the specs' harbor folder with the one line of its Posting section changed, now naming a reading at noon \
    **Snippet:**

      ```markdown
      ## Posting

      The harbor office posts the tides on the board beside the slipway and reads them out at noon.

      ## Moorings

      A boat on the inner moorings leaves at any state of the tide.
      ```

  - **Fixture:** tide-almanac \
    **Holds:** a harbor almanac of four sections, each on a subject of its own: the slipway, the bar, the fog signal and the dues \
    **Snippet:**

      ```markdown
      ## Slipway

      The slipway floods at high water on a spring tide and stays dry on a neap tide.

      ## Bar Depth

      A deep keel clears the bar two hours either side of high water.

      ## Fog Signal

      In fog the horn at the pier head sounds one long blast every two minutes.

      ## Harbor Dues

      A visiting boat pays its dues at the harbor office before its second night.
      ```

  - **Fixture:** tide-notes-citing-the-almanac \
    **Holds:** harbor notes whose one paragraph, on the horn sounding in fog, cites the almanac as a whole file \
    **Snippet:**

      ```markdown
      ## Notes

      In fog the horn at the pier head sounds one long blast every two minutes, as `docs/almanac.md` has it.
      ```

  - **Fixture:** tide-product-index-of-a-folder \
    **Holds:** the index of the specs folder, its table of one row naming the folder `harbor/` \
    **Snippet:**

      ```markdown
      # The Specs

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `harbor/` | The harbor and its tides |
      ```

  - **Fixture:** tide-harbor-folder-index \
    **Holds:** the index of the specs' harbor folder, its table naming the folder's overview and its file `posting.md` \
    **Snippet:**

      ```markdown
      # The Harbor

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `architecture.md` | The overview of the harbor |
      | `posting.md` | Where the harbor posts its tides |
      ```

  - **Fixture:** tide-harbor-folder-index-posting-row-rewritten \
    **Holds:** an index titled The Harbor, a table of two rows naming `architecture.md`, the overview, and `posting.md`, whose row names the tides and the moorings \
    **Snippet:**

      ```markdown
      # The Harbor

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `architecture.md` | The overview of the harbor |
      | `posting.md` | Where the harbor posts its tides, and who may leave the moorings |
      ```

  - **Fixture:** tide-product-harbor-of-two-sections \
    **Holds:** a file of the specs' harbor folder, of two sections, Harbor and Moorings \
    **Snippet:**

      ```markdown
      ## Harbor

      The harbor office posts the tides on the board beside the slipway.

      ## Moorings

      A boat on the inner moorings leaves at any state of the tide.
      ```

  - **Fixture:** tide-product-harbor-moorings-changed \
    **Holds:** a file of two sections, Harbor and Moorings, each of one line, the line on the moorings naming the bar \
    **Snippet:**

      ```markdown
      ## Harbor

      The harbor office posts the tides on the board beside the slipway.

      ## Moorings

      A boat on the inner moorings leaves at any state of the tide and clears the bar.
      ```

  - **Fixture:** tide-style-method-reading-a-change \
    **Holds:** the method of the check Finished style with a second sentence having a targeted run read each change against what it replaced \
    **Snippet:**

      ```markdown
      ## Finished Style

      Read each unit for a sentence that reads as a draft. A targeted run reads each change against what it replaced.
      ```

  - **Fixture:** tide-harbor-folder-index-showing-a-row \
    **Holds:** the index of the specs' harbor folder, its table under a fenced block showing how a row for `posting.md` was written once \
    **Snippet:**

      ````markdown
      # Harbor

      ```markdown
      | `posting.md` | Where the harbor posts |
      ```

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `posting.md` | Where the harbor posts its tides |
      ````

  - **Fixture:** tide-reading-checks-of-skill-form \
    **Holds:** a Specification Reading Checks table of one check, Skill form, reading the canon and the fixture files \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Skill form | `canon-specs`, `fixture-files` | `docs/style.md § Tide Style` |
      ```

  - **Fixture:** tide-fixture-file \
    **Holds:** a file of two fixtures of a harbor's tests, a high tide and a low tide \
    **Snippet:**

      ````markdown
      ## Test Fixtures

      **Records:**
        - **Fixture:** high-tide \
          **Holds:** the hour of a high tide \
          **Snippet:**

            ```text
            06:10
            ```

        - **Fixture:** low-tide \
          **Holds:** the hour of a low tide \
          **Snippet:**

            ```text
            12:25
            ```
      ````

  - **Fixture:** tide-fixture-file-low-tide-changed \
    **Holds:** a fixture file of two fixtures, the hour of a high tide, 06:10, and the hour of a low tide, 12:40 \
    **Snippet:**

      ````markdown
      ## Test Fixtures

      **Records:**
        - **Fixture:** high-tide \
          **Holds:** the hour of a high tide \
          **Snippet:**

            ```text
            06:10
            ```

        - **Fixture:** low-tide \
          **Holds:** the hour of a low tide \
          **Snippet:**

            ```text
            12:40
            ```
      ````

  - **Fixture:** tide-fixture-tests \
    **Holds:** the tests of a harbor's clock, one taking a high tide and one taking a high and a low tide \
    **Snippet:**

      ```python
      def test_a_high_tide_is_read(fixtures):
          assert hour(fixtures["high-tide"]) == 6


      def test_a_low_tide_follows_a_high_tide(fixtures):
          assert hour(fixtures["low-tide"]) > hour(fixtures["high-tide"])
      ```

  - **Fixture:** tide-eval-case \
    **Holds:** an offline eval case of the documentation scope for the Finished style check, with its task and criteria \
    **Snippet:**

      ```json
      {"scope": ["documentation"], "checks": ["Finished style"], "task": "Read the tide guide.", "criteria": "It names the hedged sentence."}
      ```

  - **Fixture:** tide-eval-case-without-a-task \
    **Holds:** an offline eval case of the documentation scope for the Finished style check, with criteria and no task \
    **Snippet:**

      ```json
      {"scope": ["documentation"], "checks": ["Finished style"], "criteria": "It names the hedged sentence."}
      ```

  - **Fixture:** tide-fixture-tests-order-changed \
    **Holds:** two Python tests of a harbor's clock, the second asserting that the hour of the high tide is less than the hour of the low tide \
    **Snippet:**

      ```python
      def test_a_high_tide_is_read(fixtures):
          assert hour(fixtures["high-tide"]) == 6


      def test_a_low_tide_follows_a_high_tide(fixtures):
          assert hour(fixtures["high-tide"]) < hour(fixtures["low-tide"])
      ```

  - **Fixture:** tide-fixture-tests-set \
    **Holds:** the settings of a set of tests naming the code the skills share as the script they test \
    **Snippet:**

      ```python
      SCRIPT_FILES = (".ai/skills/lib/",)
      ```
