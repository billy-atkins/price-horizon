## Test Fixtures

**Records:**
  - **Fixture:** tide-pair-method \
    **Holds:** a reading check for the guide, with a section for the method Where a rule lives \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Where a rule lives | `documentation` | `docs/style.md § Tide Style` |

      ### Where a rule lives

      Compare the two rules before assigning ownership.
      ```

  - **Fixture:** tide-pair-families \
    **Holds:** families for matching passages, deciding ownership, checking style, script behavior and directory placement and comparing skill descriptions with stack terms, with a separate citation question and the reading tables \
    **Snippet:**

      ```markdown
      ## Reading Units

      ### Semantic Families

      | Semantic Family | Description |
      |---|---|
      | passage-matching | Compare passages. |
      | source-attribution | Decide which passage owns a rule. |
      | spec-organization | Check directory placement. |
      | capability-contracts | Compare the skill with the stack. |
      | script-behavior | Check the implementation against its rule. |
      | style | Check the finished prose. |

      ### Classification of Reading Checks

      | Check ID | Audit | Class | Semantic Family | Target | Question | Other Evidence | Requires | Rule |
      |---|---|---|---|---|---|---|---|---|
      | candidate-equivalence | Where a rule lives | 2.2.1 | passage-matching | passage | Same rule? | other passage | | `docs/style.md § Tide Style` |
      | rule-ownership | Where a rule lives | 2.1.1 | source-attribution | passage | Right home? | same rule | candidate-equivalence | `docs/style.md § Tide Style` |
      | citation-addition | Where a rule lives | 2.1.1 | source-attribution | passage | Added rule? | citation | | `docs/style.md § Tide Style` |
      | authoring-skill-terms | Placement | 2.1.1 | capability-contracts | description | Same stack terms? | stack terms | | `docs/style.md § Tide Style` |
      | directory-placement | Placement | 2.1.1 | spec-organization | file | Right directory? | index | | `docs/style.md § Tide Style` |
      | drafting-residue | Finished style | 1.1 | style | passage | Is the wording final? | | | `docs/style.md § Tide Style` |
      | stated-reason | Finished style | 1.1 | style | passage | Does the rule give its reason? | | | `docs/style.md § Tide Style` |
      | script-follows-the-canon | Skill form | 2.1.2 | script-behavior | script unit | Does the code follow its rule? | cited text | | `docs/tides.md § Spring Tides` |

      ### Reading a Check

      | Check ID | Instructions |
      |---|---|
      | candidate-equivalence | Compare the passages. |

      #### Reading the Files of the Tests

      | Material | Instructions |
      |---|---|
      | Supporting documentation | Read the guide. |
      ```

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
    **Holds:** a Specification Reading Checks table of one check, Finished style, reading `documentation`, enforcing `docs/style.md § Tide Style` \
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
    **Holds:** a table of the limits of a share, with a working limit of 1,200 tokens and k of 0.1. The style rule fits with one guide section, but the two guide sections cannot fit together. \
    **Snippet:**

      ```markdown
      ## An Audit Assignment

      ### The Limits of a Share

      | Name | Figure | Value | Basis | Why |
      |---|---|---|---|---|
      | `W` | Working limit | 1,200 tokens | set for the test | the most one reader uses |
      | `k` | Work per token read | 0.1 | set for the test | the work each token read costs |
      | `N` | Readers at once | 4 | set for the test | the readers started together |
      ```

  - **Fixture:** tide-limits-of-a-share-holding-the-guide \
    **Holds:** a table of the limits of a share, with a working limit of 1,558 tokens and k of 1.5, a share the tide guide's two sections fit together and the rule of style does not fit with them \
    **Snippet:**

      ```markdown
      ## An Audit Assignment

      ### The Limits of a Share

      | Name | Figure | Value | Basis | Why |
      |---|---|---|---|---|
      | `W` | Working limit | 1,558 tokens | set for the test | the most one reader uses |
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
    **Holds:** a tide guide of two sections, Spring Tides and Neap Tides, the first describing how the slipway floods and the second counting three boats and saying nothing of the ferry \
    **Snippet:**

      ```markdown
      ## Spring Tides

      A spring tide follows the new moon and the full moon. The water rises higher and falls lower than on any other day of the month, so the slipway floods at high water and the outer bank dries at low water. A boat leaving the inner harbor waits for the flood, and a boat on the outer moorings checks its chain before the ebb. The harbor office posts the times of high water and low water each morning on the board beside the slipway.

      ## Neap Tides

      A neap tide follows each quarter moon, and the harbor keeps three boats afloat through it. It is a quiet tide. The water rises less and falls less than on any other day of the month, so the slipway stays dry at high water and the outer bank stays covered at low water. A boat on the inner moorings can leave at any state of the tide, and a deep keel still clears the bar. The harbor office posts the times of high water and low water each morning on the board beside the slipway.
      ```

  - **Fixture:** tide-guide-neaps-changed \
    **Holds:** a tide guide of two sections, Spring Tides and Neap Tides, the first describing how the slipway floods and the second counting three boats and closing with a sentence on the ferry \
    **Snippet:**

      ```markdown
      ## Spring Tides

      A spring tide follows the new moon and the full moon. The water rises higher and falls lower than on any other day of the month, so the slipway floods at high water and the outer bank dries at low water. A boat leaving the inner harbor waits for the flood, and a boat on the outer moorings checks its chain before the ebb. The harbor office posts the times of high water and low water each morning on the board beside the slipway.

      ## Neap Tides

      A neap tide follows each quarter moon, and the harbor keeps three boats afloat through it. It is a quiet tide. The water rises less and falls less than on any other day of the month, so the slipway stays dry at high water and the outer bank stays covered at low water. A boat on the inner moorings can leave at any state of the tide, and a deep keel still clears the bar. The harbor office posts the times of high water and low water each morning on the board beside the slipway. The ferry runs at every tide.
      ```

  - **Fixture:** tide-reading-checks-of-pairs \
    **Holds:** a Specification Reading Checks table for Directory summary currency and Whether the home holds the fact over `canon-specs`, `application-specs`, `documentation` and `other`, with Index descriptions over the specs and fixture files \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Directory summary currency | `canon-specs`, `application-specs`, `documentation`, `other` | `docs/style.md § Tide Style` |
      | Index descriptions | `canon-specs`, `application-specs`, `fixture-files` | `docs/style.md § Tide Style` |
      | Whether the home holds the fact | `canon-specs`, `application-specs`, `documentation`, `other` | `docs/style.md § Tide Style` |
      ```

  - **Fixture:** tide-notes-citing \
    **Holds:** harbor notes whose one paragraph, on line 3, cites the rule of style by its section and refers to the tide guide as a whole file and to the follow-ups file, and whose table of checks cites the rule of style in its Enforces column \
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
    **Holds:** harbor notes opening with a comment line, whose one paragraph, on line 5, cites the rule of style by its section and refers to the tide guide as a whole file and to the follow-ups file, and whose table of checks cites the rule of style in its Enforces column \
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
    **Holds:** the overview of the specs' harbor folder, of two sections, Posting and Moorings, the first saying where the harbor posts its tides and naming no hour they are read out \
    **Snippet:**

      ```markdown
      ## Posting

      The harbor office posts the tides on the board beside the slipway.

      ## Moorings

      A boat on the inner moorings leaves at any state of the tide.
      ```

  - **Fixture:** tide-product-overview-posting-changed \
    **Holds:** the overview of the specs' harbor folder, of two sections, Posting and Moorings, the first saying where the harbor posts its tides and that it reads them out at noon \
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
    **Holds:** harbor notes whose one paragraph, on the horn sounding in fog, refers to the almanac as a whole file \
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
    **Holds:** the index of the specs' harbor folder, its table naming the folder's overview and its file `posting.md`, described by the tides alone \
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
    **Holds:** a file of the specs' harbor folder, of two sections, Harbor and Moorings, the second naming no bar \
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

  - **Fixture:** tide-reading-units-reading-a-change \
    **Holds:** a Reading Units table of one check, Finished style, its Reads Changes `true` \
    **Snippet:**

      ```markdown
      ## Reading Units

      | Audit | Unit | Reads Changes |
      |---|---|---|
      | Finished style | each section | true |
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
    **Holds:** a file of two fixtures of a harbor's tests, a high tide at 06:10 and a low tide at 12:25 \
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
    **Holds:** the tests of a harbor's clock, one taking a high tide and one taking a high and a low tide and asserting that the low one's hour is the later \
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
      SCRIPT_FILES = (".ai/skills/lib/spec-of-record/",)
      ```

  - **Fixture:** tide-guide-of-boats \
    **Holds:** a guide of one section, Harbor Boats, whose own text is only the label of its records, of one boat named ferry, berthed at the outer slipway \
    **Snippet:**

      ```markdown
      ## Harbor Boats

      **Records:**
        - **Name:** ferry \
          **Berth:** the outer slipway
      ```

  - **Fixture:** tide-guide-of-boats-ferry-moved \
    **Holds:** a guide of one section, Harbor Boats, whose own text is only the label of its records, of one boat named ferry berthed at the inner slipway \
    **Snippet:**

      ```markdown
      ## Harbor Boats

      **Records:**
        - **Name:** ferry \
          **Berth:** the inner slipway
      ```

  - **Fixture:** tide-notes-citing-the-boats \
    **Holds:** harbor notes whose one paragraph says where the ferry lies and refers to the guide's section Harbor Boats for it \
    **Snippet:**

      ```markdown
      ## Notes

      The ferry lies at the outer slipway, as `docs/tides.md § Harbor Boats` records.
      ```

  - **Fixture:** tide-guide-opening \
    **Holds:** a guide of one section, Slipway, under an opening of one paragraph before its first heading \
    **Snippet:**

      ```markdown
      The guide gives the tides.

      ## Slipway

      The slipway floods at high water.
      ```

  - **Fixture:** tide-guide-opening-longer \
    **Holds:** a guide of one section, Slipway, under an opening of two paragraphs before its first heading \
    **Snippet:**

      ```markdown
      The guide gives the tides.

      The harbor office keeps it, and prints it each spring.

      ## Slipway

      The slipway floods at high water.
      ```

  - **Fixture:** tide-guide-asking \
    **Holds:** a guide of one section, Slipway, its one paragraph closing on a question \
    **Snippet:**

      ```markdown
      ## Slipway

      The slipway floods at high water. When does it dry?
      ```

  - **Fixture:** tide-notes-showing-a-citation \
    **Holds:** harbor notes citing the rule of style only in an example, once in a fenced block and once in its Specimen section, and referring to `docs/fog.md`, a file the project does not hold, in a section of its own \
    **Snippet:**

      ````markdown
      ## Notes

      ### Example of giving a time

      #### Example Introductions

      **Records:**
        - **Name:** giving-a-time \
          **Purpose:** Example to follow \
          **Expected Behavior:** The note gives the harbor's own time.

      #### Worked Example

      ```text
      High water stands at six, as `docs/style.md § Tide Style` has it.
      ```

      #### Specimen

      Low water stands at noon, as `docs/style.md § Tide Style` has it.

      ### Fog

      The horn sounds in fog, as `docs/fog.md § Horn` has it.
      ````

  - **Fixture:** tide-guide-of-one-long-line \
    **Holds:** a guide of one section, Bar, whose one paragraph is one line of three sentences, longer than a hundred characters \
    **Snippet:**

      ```markdown
      ## Bar

      The bar dries at low water on a spring tide. A deep keel waits for the flood. The outer bank marks the way in for a boat coming from the north.
      ```

  - **Fixture:** tide-reading-checks-of-the-instructions \
    **Holds:** a Specification Reading Checks table of two checks, Agent agnostic reading the canon and `other`, and Principles held reading the canon \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Agent agnostic | `canon-specs`, `other` | `docs/style.md § Tide Style` |
      | Principles held | `canon-specs` | `docs/style.md § Tide Style` |
      ```

  - **Fixture:** tide-agents-naming-a-helper \
    **Holds:** a root instructions file of two sections, the project's own naming `tools/tide-clock.txt`, and the one titled Spec of Record naming an opt-in helper, `tools/tide-helper.txt`, and the skills' folder \
    **Snippet:**

      ```markdown
      # Agent Instructions

      ## The Harbor's Own

      Wind the clock as `tools/tide-clock.txt` has it.

      ## Spec of Record

      A person using the tide board's own agent finds its helper at `tools/tide-helper.txt`. The skills stand in `.ai/skills/`.
      ```

  - **Fixture:** tide-agents-citing-the-style-twice \
    **Holds:** a root instructions file of two sections, the project's own and the one titled Spec of Record, each giving the rule of style in the same words and citing it \
    **Snippet:**

      ```markdown
      # Agent Instructions

      ## The Harbor's Own

      A tide table gives each time in the harbor's own time, as `docs/style.md § Tide Style` has it.

      ## Spec of Record

      A tide table gives each time in the harbor's own time, as `docs/style.md § Tide Style` has it.
      ```

  - **Fixture:** tide-clock-claim \
    **Holds:** a claim about the clock's shared command interface, a file-wide claim and a claim about a missing option \
    **Snippet:**

      ```markdown
      ## Tide Style

      The commands in `.ai/skills/lib/clock.py` appear in `--help`. The `.ai/skills/ferry/` skill shares this entry point.
      Every definition in `.ai/skills/lib/clock.py` contributes to `--help`.
      The clock has a `--missing` option.
      ```

  - **Fixture:** tide-clock-entry \
    **Holds:** an entry script that calls the clock's shared parser \
    **Snippet:**

      ```python
      from clock import main
      main()
      ```

  - **Fixture:** tide-clock-before \
    **Holds:** a clock with dock(time), the hour before its reading is extracted, the bell before renaming and a lamp, with an unchanged sunrise definition \
    **Snippet:**

      ```python
      def hour(time):
          value = time.hour
          return value % 24


      def bell(time):
          return time.minute


      def lamp(time):
          return time.second


      def sunrise(time):
          return time.sunrise


      def dock(time):
          return time.dock
      ```

  - **Fixture:** tide-clock-after \
    **Holds:** the reading extracted from the hour, a renamed bell, the surviving sunrise, an entirely new tide and dock(time, zone=None) \
    **Snippet:**

      ```python
      def hour(time):
          return reading(time)


      def reading(time):
          value = time.hour
          return value % 24


      def chime(time):
          return time.minute


      def sunrise(time):
          return time.sunrise


      def tide(time):
          return time.tide


      def dock(time, zone=None):
          return time.dock
      ```

  - **Fixture:** tide-clock-change-rule \
    **Holds:** the clock project's Reading Units table asking for the change to each definition \
    **Snippet:**

      ```markdown
      ## Reading Units

      | Audit | Unit | Reads Changes |
      |---|---|---|
      | Skill form | each definition | true |
      ```

  - **Fixture:** tide-clock-callers \
    **Holds:** the harbor reading its clock by import, alias and attribute, with an independent service using a tide of its own \
    **Snippet:**

      ```python
      import clock
      import weather
      from clock import tide as forecast


      def read_tide(time):
          return forecast(time)


      def light(time):
          return clock.lamp(time)


      def ring(time):
          return clock.bell(time)


      def wind(time):
          return weather.tide(time)
      ```

  - **Fixture:** tide-clock-shared-reads \
    **Holds:** a test taking only the high tide from a shared declaration \
    **Snippet:**

      ```python
      READS = ("harbor.md", "high-tide", "low-tide")


      @pytest.mark.reads(*READS[:2])
      def test_a_high_tide_is_read(fixtures):
          assert hour(fixtures["high-tide"]) == 6
      ```

  - **Fixture:** tide-clock-citing-the-style \
    **Holds:** a harbor clock's code citing the rule of style four times by a spec annotation: at its head, over a constant with a second constant on the line right after it, over a function and over a method with a decorator \
    **Snippet:**

      ```python
      # @canon-spec: docs/style.md § Tide Style
      """The harbor's clock."""

      HOURS = 24

      # @canon-spec: docs/style.md § Tide Style
      OFFSETS = {
          "spring": 1}
      UNSET = None


      # @canon-spec: docs/style.md § Tide Style
      def hour(time):
          return time.hour


      class Clock:
          # @canon-spec: docs/style.md § Tide Style
          @property
          def now(self):
              return hour(self.time)
      ```

  - **Fixture:** tide-notes-citing-the-instructions \
    **Holds:** harbor notes of three passages, on lines 3, 5 and 7, citing the root instructions by the project's own section, by the section titled Spec of Record and as a whole file \
    **Snippet:**

      ```markdown
      ## Notes

      The harbor's own words stand in `AGENTS.md § The Harbor's Own`.

      The added words stand in `AGENTS.md § Spec of Record`.

      The style stands in [`AGENTS.md`](/AGENTS.md).
      ```

  - **Fixture:** tide-helper \
    **Holds:** a helper's one line, pointing its tool at the instructions \
    **Snippet:**

      ```text
      read AGENTS.md
      ```

  - **Fixture:** tide-station-stack \
    **Holds:** the Python code root for Stations with a linked literal exclusion, patterns for repeated output and a reference to an included source \
    **Snippet:**

      ```markdown
      ## The Parts

      | Part | Language | Code Roots | Excluded |
      |---|---|---|---|
      | Stations | Python | `stations/` | [`stations/quay/receipt.data`](/stations/quay/receipt.data), `stations/**/.meter.lock`, `stations/**/generated/`, `stations/*/sample-*.data` |

      The shore gauge reads [`stations/quay/gauge.py`](/stations/quay/gauge.py).
      ```

  - **Fixture:** tide-station-dependencies \
    **Holds:** a surviving dependency in a station stack \
    **Snippet:**

      ```markdown
      ## What the parts rely on

      | Technology | Kind | Purpose |
      |---|---|---|
      | SQLite | Database | Store gauge readings |
      ```

  - **Fixture:** tide-placement-check \
    **Holds:** the reading check for application stack placement \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Placement | `application-specs` | `docs/style.md § Tide Style` |

      ### Placement

      Check file placement and the terms used by the station skills.
      ```

  - **Fixture:** tide-station-authoring-skills \
    **Holds:** the `station-readings` skill for writing a gauge reading for Stations in Python \
    **Snippet:**

      ```markdown
      ## Authoring Skills

      **Reference Key:** Skill \
      **Required:** Use When

      | Skill | Use When |
      |---|---|
      | `station-readings` | Writing a gauge reading for Stations in Python |
      ```

  - **Fixture:** tide-placement-method \
    **Holds:** a comparison of a station task with the stack's terms \
    **Snippet:**

      ```markdown
      ## Placement

      Read a station task against the stack's terms.
      ```

  - **Fixture:** tide-station-registry \
    **Holds:** a registry naming the implementation skill \
    **Snippet:**

      ```markdown
      ## Registered Skills

      ### Skill Registrations

      **Records:**
        - **Skill:** implement-specs \
          **The Rules It Serves:**
            - `specs/methodology/`
      ```

  - **Fixture:** tide-station-instructions \
    **Holds:** instructions for the station operator \
    **Snippet:**

      ```markdown
      # Station readings

      Read the gauge at high tide.
      ```

  - **Fixture:** tide-station-complete \
    **Holds:** the YAML stack for Stations with two skills for the same Atmos configuration task \
    **Snippet:**

      ```markdown
      ## The Parts

      | Part | Language | Code Roots | Excluded |
      |---|---|---|---|
      | Stations | YAML | `stations/` | none |

      ## What the parts rely on

      | Technology | Kind | Purpose |
      |---|---|---|
      | Atmos | Configuration | Configure stations |

      ## Authoring Skills

      **Reference Key:** Skill \
      **Required:** Use When

      | Skill | Use When |
      |---|---|
      | `station-readings` | Configuring Stations in Atmos |
      | `station-settings` | Configuring Stations in Atmos |
      ```

  - **Fixture:** tide-station-bad-choices \
    **Holds:** a registered skill, a path, a missing skill and a row without a task \
    **Snippet:**

      ```markdown
      ## Authoring Skills

      **Reference Key:** Skill \
      **Required:** Use When

      | Skill | Use When |
      |---|---|
      | `implement-specs` | Writing Stations |
      | `../other` | Configuring Stations |
      | `missing` | Testing Stations |
      | `station-readings` | |
      ```

  - **Fixture:** tide-station-task \
    **Holds:** a station task named in prose \
    **Snippet:**

      ```markdown
      ## Work

      Writing a gauge reading means logging the high tide.
      ```

  - **Fixture:** tide-station-renamed \
    **Holds:** a new name for the same task in prose \
    **Snippet:**

      ```markdown
      ## Work

      Registering a measurement means logging the high tide.
      ```

  - **Fixture:** tide-station-task-table \
    **Holds:** the definition of a station task in a project table \
    **Snippet:**

      ```markdown
      ## Work

      | Task | Meaning |
      |---|---|
      | Writing a gauge reading | Logging the high tide |
      ```

  - **Fixture:** tide-station-renamed-table \
    **Holds:** the same definition with a new task name in the project table \
    **Snippet:**

      ```markdown
      ## Work

      | Task | Meaning |
      |---|---|
      | Registering a measurement | Logging the high tide |
      ```

  - **Fixture:** tide-station-defining-choice \
    **Holds:** another skill whose description explains the task \
    **Snippet:**

      ```markdown
      ## Authoring Skills

      **Reference Key:** Skill \
      **Required:** Use When

      | Skill | Use When |
      |---|---|
      | `tide-log` | Writing a gauge reading means recording the tide at noon |
      ```

  - **Fixture:** tide-further-null-reason \
    **Holds:** a request for further reading with a null reason \
    **Snippet:**

      ```text
      {"kind": "further", "check": "Finished style", "searches": "all", "reason": null}
      ```

  - **Fixture:** tide-overlapping-input \
    **Holds:** a shared source at two overlapping ranges and a separate earlier version for checking delivery cost and ownership \
    **Snippet:**

      ```json
      {"source":"docs/tides.md","current":[[1,4],[3,6]],"earlier":[[3,4]],"earlier_text":["Tide times were approximate.","Each crossing depended on daylight."],"distinct_current_lines":6,"distinct_earlier_lines":2}
      ```

  - **Fixture:** harbor-clock-instruction \
    **Holds:** the root instructions citing the style rule in both sections and adding a clock instruction to the harbour section \
    **Snippet:**

      ```markdown
      # Agent Instructions

      ## The Harbor's Own

      Wind the clock.

      A tide table gives each time in the harbor's own time, as `docs/style.md § Tide Style` has it.

      ## Spec of Record

      A tide table gives each time in the harbor's own time, as `docs/style.md § Tide Style` has it.
      ```

  - **Fixture:** harbor-flood-instruction \
    **Holds:** the root instructions citing the style rule and naming the flooded slipway in both sections \
    **Snippet:**

      ```markdown
      # Agent Instructions

      ## The Harbor's Own

      A tide table gives each time in the harbor's own time, and the slipway floods, as `docs/style.md § Tide Style` has it.

      ## Spec of Record

      A tide table gives each time in the harbor's own time, and the slipway floods, as `docs/style.md § Tide Style` has it.
      ```

  - **Fixture:** harbor-clock-next-hour \
    **Holds:** the clock with four style annotations, its hour function returning the following hour \
    **Snippet:**

      ```python
      # @canon-spec: docs/style.md § Tide Style
      """The harbor's clock."""

      HOURS = 24

      # @canon-spec: docs/style.md § Tide Style
      OFFSETS = {
          "spring": 1}
      UNSET = None


      # @canon-spec: docs/style.md § Tide Style
      def hour(time):
          return time.hour + 1


      class Clock:
          # @canon-spec: docs/style.md § Tide Style
          @property
          def now(self):
              return hour(self.time)
      ```

  - **Fixture:** harbor-high-reader \
    **Holds:** the high tide test on its own, reading high-tide at six \
    **Snippet:**

      ```python
      def test_a_high_tide_is_read(fixtures):
          assert hour(fixtures["high-tide"]) == 6
      ```

  - **Fixture:** harbor-lost-import \
    **Holds:** the harbour with the import of forecast removed, read_tide still calling forecast, light and ring using clock and wind using weather \
    **Snippet:**

      ```python
      import clock
      import weather


      def read_tide(time):
          return forecast(time)


      def light(time):
          return clock.lamp(time)


      def ring(time):
          return clock.bell(time)


      def wind(time):
          return weather.tide(time)
      ```

  - **Fixture:** harbor-clock-alias \
    **Holds:** the harbour reading tide through a module re-exported by the station as gauge and imported as board \
    **Snippet:**

      ```python
      from station import gauge as board


      def read_tide(time):
          return board.tide(time)
      ```

  - **Fixture:** station-clock-export \
    **Holds:** a station exporting the clock as gauge \
    **Snippet:**

      ```python
      import clock as gauge
      ```

  - **Fixture:** tide-clock-delegates \
    **Holds:** the clock after handing the hour calculation to another module \
    **Snippet:**

      ```python
      from station import reading


      def hour(time):
          return reading(time)
      ```

  - **Fixture:** tide-station-reading \
    **Holds:** the hour calculation taken from the clock and an unrelated addition \
    **Snippet:**

      ```python
      def reading(time):
          value = time.hour
          return value % 24


      def noon(time):
          return time.hour == 12
      ```

  - **Fixture:** tide-keys-before \
    **Holds:** shared fixture keys for high and low tides \
    **Snippet:**

      ```python
      TIDES = ("high-tide", "low-tide")
      ```

  - **Fixture:** tide-keys-after \
    **Holds:** shared fixture keys with the low tide removed \
    **Snippet:**

      ```python
      TIDES = ("high-tide",)
      ```

  - **Fixture:** tide-keys-imported \
    **Holds:** the harbor tests reading the tides through a shared list of keys \
    **Snippet:**

      ```python
      from tides import TIDES as keys


      @pytest.mark.reads("harbor.md", *keys)
      def test_the_tides(fixtures):
          assert all(fixtures[key] for key in keys)
      ```

  - **Fixture:** tide-station-forecast \
    **Holds:** the station exporting the clock's tide as forecast \
    **Snippet:**

      ```python
      from clock import tide as forecast
      ```

  - **Fixture:** tide-forecast-caller \
    **Holds:** the harbor calling the name exported by the station \
    **Snippet:**

      ```python
      from station import forecast


      def read_tide(time):
          return forecast(time)
      ```

  - **Fixture:** tide-guide-with-notes \
    **Holds:** the Spring Tides and Neap Tides guide with Notes and Checks as two further sections, for a shared reading of each section \
    **Snippet:**

      ```text
      ## Spring Tides

      A spring tide follows the new moon and the full moon. The water rises higher and falls lower than on any other day of the month, so the slipway floods at high water and the outer bank dries at low water. A boat leaving the inner harbor waits for the flood, and a boat on the outer moorings checks its chain before the ebb. The harbor office posts the times of high water and low water each morning on the board beside the slipway.

      ## Neap Tides

      A neap tide follows each quarter moon, and the harbor keeps three boats afloat through it. It is a quiet tide. The water rises less and falls less than on any other day of the month, so the slipway stays dry at high water and the outer bank stays covered at low water. A boat on the inner moorings can leave at any state of the tide, and a deep keel still clears the bar. The harbor office posts the times of high water and low water each morning on the board beside the slipway.

      ## Notes

      Each time is the harbor's own, as `docs/style.md § Tide Style` has it. A neap tide follows each quarter moon, as `docs/tides.md` has it, and the work left stands in `.ai/follow-ups.md`.

      ## Checks

      | Check | Enforces |
      |---|---|
      | Times | `docs/style.md § Tide Style` |
      ```

  - **Fixture:** damaged-receipt \
    **Holds:** an opening brace without a closing one, a truncated pre-pass receipt \
    **Snippet:**

      ```text
      {
      ```

  - **Fixture:** tide-construct-readings \
    **Holds:** a binary rule in prose, a Basic Table whose meanings mention a trigger and a guard, and a Decision Table elsewhere in the file \
    **Snippet:**

      ```markdown
      ## Boarding

      A passenger with a ticket boards. A passenger without one waits.

      ## Terms

      **Reference Key:** Word

      | Word | Meaning |
      |---|---|
      | Bell | trigger |
      | Ticket | guard |

      ## Crossing

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** Ready?, Paid?

      | Ready? | Paid? | Result |
      |---|---|---|
      | true | true | board |
      | true | false | buy |
      | false | - | wait |
      ```

  - **Fixture:** tide-construct-unknown \
    **Holds:** the boarding rules with an unrecognized crossing construct \
    **Snippet:**

      ```markdown
      ## Boarding

      A passenger with a ticket boards. A passenger without one waits.

      ## Terms

      **Reference Key:** Word

      | Word | Meaning |
      |---|---|
      | Bell | trigger |
      | Ticket | guard |

      ## Crossing

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Unknown` \
      **Conditions:** Ready?, Paid?

      | Ready? | Paid? | Result |
      |---|---|---|
      | true | true | board |
      | true | false | buy |
      | false | - | wait |
      ```

  - **Fixture:** tide-construct-condition \
    **Holds:** the boarding rules with a changed meaning for Ticket \
    **Snippet:**

      ```markdown
      ## Boarding

      A passenger with a ticket boards. A passenger without one waits.

      ## Terms

      **Reference Key:** Word

      | Word | Meaning |
      |---|---|
      | Bell | trigger |
      | Ticket | condition |

      ## Crossing

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** Ready?, Paid?

      | Ready? | Paid? | Result |
      |---|---|---|
      | true | true | board |
      | true | false | buy |
      | false | - | wait |
      ```

  - **Fixture:** tide-construct-traveler \
    **Holds:** the boarding rules with a changed passenger description outside the table \
    **Snippet:**

      ```markdown
      ## Boarding

      A traveler with a ticket boards. A traveler without one waits.

      ## Terms

      **Reference Key:** Word

      | Word | Meaning |
      |---|---|
      | Bell | trigger |
      | Ticket | guard |

      ## Crossing

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** Ready?, Paid?

      | Ready? | Paid? | Result |
      |---|---|---|
      | true | true | board |
      | true | false | buy |
      | false | - | wait |
      ```

  - **Fixture:** tide-construct-logs \
    **Holds:** the boarding rules followed by a separate list of log records \
    **Snippet:**

      ```markdown
      ## Boarding

      A passenger with a ticket boards. A passenger without one waits.

      ## Logs

      **Records:**
        - **Name:** log
      ```

  - **Fixture:** tide-clock-unused-entry \
    **Holds:** an entry script importing the shared parser without calling it \
    **Snippet:**

      ```python
      from clock import main
      pass
      ```

  - **Fixture:** tide-clock-context-before \
    **Holds:** the clock before the change with an extended unchanged sunrise definition \
    **Snippet:**

      ```python
      def hour(time):
          value = time.hour
          return value % 24


      def bell(time):
          return time.minute


      def lamp(time):
          return time.second


      def sunrise(time):
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          return time.sunrise


      def dock(time):
          return time.dock
      ```

  - **Fixture:** tide-parser-before \
    **Holds:** the clock before the change with the shared parser, command table and caller \
    **Snippet:**

      ```python
      def hour(time):
          value = time.hour
          return value % 24


      def bell(time):
          return time.minute


      def lamp(time):
          return time.second


      def sunrise(time):
          return time.sunrise


      def dock(time):
          return time.dock

      import argparse

      COMMANDS = {"--hour": hour}

      def main():
          parser = argparse.ArgumentParser()
          for name in COMMANDS:
              parser.add_argument(name)
          return parser

      def display(time):
          return hour(time)

      def unrelated():
          return "--other"
      ```

  - **Fixture:** tide-clock-context-after \
    **Holds:** the clock after the change with an extended unchanged sunrise definition \
    **Snippet:**

      ```python
      def hour(time):
          return reading(time)


      def reading(time):
          value = time.hour
          return value % 24


      def chime(time):
          return time.minute


      def sunrise(time):
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          # unchanged context
          return time.sunrise


      def tide(time):
          return time.tide


      def dock(time, zone=None):
          return time.dock
      ```

  - **Fixture:** tide-parser-after \
    **Holds:** the clock after the change with the shared parser, command table and caller \
    **Snippet:**

      ```python
      def hour(time):
          return reading(time)


      def reading(time):
          value = time.hour
          return value % 24


      def chime(time):
          return time.minute


      def sunrise(time):
          return time.sunrise


      def tide(time):
          return time.tide


      def dock(time, zone=None):
          return time.dock

      import argparse

      COMMANDS = {"--hour": hour}

      def main():
          parser = argparse.ArgumentParser()
          for name in COMMANDS:
              parser.add_argument(name)
          return parser

      def display(time):
          return hour(time)

      def unrelated():
          return "--other"
      ```

  - **Fixture:** tide-repeated-links \
    **Holds:** numbered guide lines repeating a full link and a local link with the same heading \
    **Snippet:**

      ```text
      1: ## Spring Tides [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      2:  [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      3: See [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      4:  [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      5: ## Neap Tides [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      6:  [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      7: See [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      ```

  - **Fixture:** tide-colliding-links \
    **Holds:** the repeated guide links beside a literal citation abbreviation \
    **Snippet:**

      ```text
      1: ## Spring Tides [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      2:  [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      3: See [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      4:  [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      5: ## Neap Tides [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      6:  [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      7: See [`docs/tides.md § Spring Tides`](/docs/tides.md#spring-tides) and [`§ Tide Guide § Spring Tides`](#spring-tides).
      ⟦1 Spring Tides⟧
      ```

  - **Fixture:** tide-library-receivers \
    **Holds:** calls to string and hash methods sharing names with imported clock functions and a call on an unknown receiver \
    **Snippet:**

      ```python
      import hashlib
      import re
      from clock import strip, digest

      def display(text, clock):
          re.sub("a", "b", text).strip("-")
          "abc".strip()
          hashlib.sha256(text.encode()).digest()
          strip(text)
          digest(text)
          clock.strip()
      ```

  - **Fixture:** tide-clock-dispatch \
    **Holds:** a command parser and dispatcher called together by the clock's main function \
    **Snippet:**

      ```python
      import argparse


      def parse():
          parser = argparse.ArgumentParser()
          parser.add_argument("--hour")
          return parser.parse_args()


      def dispatch(args):
          return args.hour


      def main():
          return dispatch(parse())
      ```

  - **Fixture:** tide-clock-option \
    **Holds:** a guide citing the hour option that the clock dispatches \
    **Snippet:**

      ```markdown
      ## Clock

      The clock in `.ai/skills/lib/clock.py` displays the value of `--hour`.
      ```

  - **Fixture:** tide-shadowed-alias \
    **Holds:** a clock parameter shadowing the alias of an imported module at a method call \
    **Snippet:**

      ```python
      import time as clock


      def display(clock):
          return clock.hour()
      ```

  - **Fixture:** tide-family-style-check \
    **Holds:** a Finished style check with its method section covering both questions in the style family \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Finished style | `documentation` | `docs/style.md § Tide Style` |

      ### Finished style

      Check the wording and the reason for the rule.
      ```

  - **Fixture:** tide-reader-first \
    **Holds:** the first revision of a package reader \
    **Snippet:**

      ```python
      version = 1
      ```

  - **Fixture:** tide-reader-second \
    **Holds:** the second revision of a package reader \
    **Snippet:**

      ```python
      version = 2
      ```

  - **Fixture:** tide-clock-value \
    **Holds:** a clock returning the tide \
    **Snippet:**

      ```python
      def tide(): return 1
      ```

  - **Fixture:** tide-clock-reading \
    **Holds:** a skill reading a flat clock module \
    **Snippet:**

      ```python
      import clock
      def read():
          return clock.tide()
      ```

  - **Fixture:** tide-clock-watch \
    **Holds:** a caller importing a clock under an alias \
    **Snippet:**

      ```python
      from docks import clock as watch
      watch.tide()
      ```

  - **Fixture:** tide-clock-qualified \
    **Holds:** a caller qualifying the clock with its package \
    **Snippet:**

      ```python
      import docks.clock
      docks.clock.tide()
      ```

  - **Fixture:** tide-clock-relative \
    **Holds:** a caller importing the tide under a relative alias \
    **Snippet:**

      ```python
      from .clock import tide as read
      read()
      ```

  - **Fixture:** tide-clock-sibling \
    **Holds:** a caller using a sibling clock \
    **Snippet:**

      ```python
      from . import clock
      clock.tide()
      ```

  - **Fixture:** tide-watch-relative \
    **Holds:** a relative export of the clock as watch \
    **Snippet:**

      ```python
      from . import clock as watch
      ```

  - **Fixture:** tide-watch-absolute \
    **Holds:** an absolute export of the clock as watch \
    **Snippet:**

      ```python
      import docks.clock as watch
      ```

  - **Fixture:** tide-watch-qualified \
    **Holds:** a caller using a watch through its package \
    **Snippet:**

      ```python
      import docks
      docks.watch.tide()
      ```

  - **Fixture:** tide-watch-local \
    **Holds:** a caller importing the watch under a local name \
    **Snippet:**

      ```python
      from docks import watch as local
      local.tide()
      ```

  - **Fixture:** tide-watch-package \
    **Holds:** an alias for the package containing the clock \
    **Snippet:**

      ```python
      from . import sub as watch
      ```

  - **Fixture:** tide-watch-guarded \
    **Holds:** an optional import of the tide function \
    **Snippet:**

      ```python
      try:
          from .sub.clock import tide
      except ImportError:
          pass
      ```

  - **Fixture:** tide-watch-star \
    **Holds:** an import of all clock exports \
    **Snippet:**

      ```python
      from .sub.clock import *
      ```

  - **Fixture:** tide-watch-nested \
    **Holds:** a caller reaching the clock through a package alias \
    **Snippet:**

      ```python
      from docks import watch as local
      local.clock.tide()
      ```

  - **Fixture:** tide-watch-direct \
    **Holds:** a caller importing the exported tide \
    **Snippet:**

      ```python
      from docks import tide
      tide()
      ```

  - **Fixture:** tide-reads-absolute \
    **Holds:** a test importing its fixture declaration through the tests package \
    **Snippet:**

      ```python
      from tests.helpers import READS
      @pytest.mark.reads(*READS)
      def test_read(): pass
      ```

  - **Fixture:** tide-reads-relative \
    **Holds:** a test importing its fixture declaration from a sibling \
    **Snippet:**

      ```python
      from .helpers import READS
      @pytest.mark.reads(*READS)
      def test_read(): pass
      ```

  - **Fixture:** tide-reads-removed \
    **Holds:** the earlier shared fixture declaration \
    **Snippet:**

      ```python
      READS = ('file.md', 'key')
      ```

  - **Fixture:** tide-layer-reader \
    **Holds:** a caller following one path through ten pairs of aliases \
    **Snippet:**

      ```python
      import layer0
      layer0.left.right.left.right.left.right.left.right.left.right.tide()
      ```

  - **Fixture:** tide-layer-0 \
    **Holds:** the two aliases of layer1 exported by layer0 \
    **Snippet:**

      ```python
      import layer1 as left
      import layer1 as right
      ```

  - **Fixture:** tide-layer-1 \
    **Holds:** the two aliases of layer2 exported by layer1 \
    **Snippet:**

      ```python
      import layer2 as left
      import layer2 as right
      ```

  - **Fixture:** tide-layer-2 \
    **Holds:** the two aliases of layer3 exported by layer2 \
    **Snippet:**

      ```python
      import layer3 as left
      import layer3 as right
      ```

  - **Fixture:** tide-layer-3 \
    **Holds:** the two aliases of layer4 exported by layer3 \
    **Snippet:**

      ```python
      import layer4 as left
      import layer4 as right
      ```

  - **Fixture:** tide-layer-4 \
    **Holds:** the two aliases of layer5 exported by layer4 \
    **Snippet:**

      ```python
      import layer5 as left
      import layer5 as right
      ```

  - **Fixture:** tide-layer-5 \
    **Holds:** the two aliases of layer6 exported by layer5 \
    **Snippet:**

      ```python
      import layer6 as left
      import layer6 as right
      ```

  - **Fixture:** tide-layer-6 \
    **Holds:** the two aliases of layer7 exported by layer6 \
    **Snippet:**

      ```python
      import layer7 as left
      import layer7 as right
      ```

  - **Fixture:** tide-layer-7 \
    **Holds:** the two aliases of layer8 exported by layer7 \
    **Snippet:**

      ```python
      import layer8 as left
      import layer8 as right
      ```

  - **Fixture:** tide-layer-8 \
    **Holds:** the two aliases of layer9 exported by layer8 \
    **Snippet:**

      ```python
      import layer9 as left
      import layer9 as right
      ```

  - **Fixture:** tide-layer-9 \
    **Holds:** the two aliases of layer10 exported by layer9 \
    **Snippet:**

      ```python
      import layer10 as left
      import layer10 as right
      ```

  - **Fixture:** tide-reader-own-package \
    **Holds:** a reader importing an alias from its package \
    **Snippet:**

      ```python
      from . import READS as selected
      @pytest.mark.reads(*selected)
      def test_read(): pass
      ```

  - **Fixture:** tide-reader-parent-package \
    **Holds:** a reader importing an alias from its parent package \
    **Snippet:**

      ```python
      from .. import READS as ancestor
      @pytest.mark.reads(*ancestor)
      def test_read(): pass
      ```

  - **Fixture:** tide-reader-provider \
    **Holds:** a reader using the declaration through a module alias \
    **Snippet:**

      ```python
      from . import provider as source
      @pytest.mark.reads(*source.READS)
      def test_read(): pass
      ```

  - **Fixture:** clock-imported-by-name \
    **Holds:** a module exposing the clock through an ordinary import \
    **Snippet:**

      ```python
      import clock
      ```

  - **Fixture:** clock-imported-by-child \
    **Holds:** a module exposing the clock by importing its hour module \
    **Snippet:**

      ```python
      import clock.hour
      ```

  - **Fixture:** clock-via-docks \
    **Holds:** a caller asking the clock through the docks package \
    **Snippet:**

      ```python
      import docks
      docks.clock.tide()
      ```

  - **Fixture:** clock-tide-export \
    **Holds:** a package re-exporting a tide without calling it \
    **Snippet:**

      ```python
      from ._clock import tide
      ```
