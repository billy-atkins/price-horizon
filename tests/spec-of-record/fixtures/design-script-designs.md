## Test Fixtures

**Records:**
  - **Fixture:** design-retargeting-a-proving-check \
    **Holds:** a design whose one step holds three Drafts: one removing the check loaf-proved-an-hour, one adding the check dough-proved, and one of `.ai/skills/lib/spec-of-record/oven.py` with an annotation citing each \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The proving rule has changed." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The proving rule has changed.

      ## Design Goals

      **Records:**
        - **Name:** current-crossing-information \
          **Description:** The proving check uses the revised duration.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read `specs/methodology/loaves.md § Proving § Script Checks`.

      ### Assessed Areas

      **Records:**
        - **Area:** `specs/methodology/loaves.md § Proving § Script Checks` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** update-the-published-guide \
          **Goals:**
            - current-crossing-information

          **Description:** The proving check uses the revised duration.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** crossing-information-updated \
          **What:** `specs/methodology/loaves.md § Proving § Script Checks`, `.ai/skills/lib/spec-of-record/oven.py` \
          **Why:** The proving rule has changed. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `specs/methodology/loaves.md § Proving § Script Checks [Name: loaf-proved-an-hour]` \
              **Operation:** remove

            - **Place:** `specs/methodology/loaves.md § Proving § Script Checks [Name: dough-proved]` \
              **Operation:** add \
              **Snippet:**

                ```markdown
                  - **Name:** dough-proved \
                    **Tests:** the dough is proved \
                    **Reads:**
                      - `canon-specs`

                    **Carried Out By:**
                      - `.ai/skills/bake-bread/` `--check-proving`
                ```

            - **Place:** `.ai/skills/lib/spec-of-record/oven.py` \
              **Snippet:**

                ```python
                # @canon-spec: specs/methodology/loaves.md § Proving § Script Checks [Name: dough-proved]
                def prove():
                    pass

                # @canon-spec: specs/methodology/loaves.md § Proving § Script Checks [Name: loaf-proved-an-hour]
                def old_check():
                    pass
                ```

          **Objectives:**
            - **Name:** current-information-published \
              **Goals:**
                - current-crossing-information

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The proving check uses the revised duration.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** route-guide \
    **Holds:** a guide whose table Routes is keyed by Island and Zone, its sections Return and Crossing each referring to one of its rows, the Island of the first `West Pier` and of the second `West  Pier`, with two spaces \
    **Snippet:**

      ````markdown
      # Island Guide

      ## Routes

      **Table Name:** Routes \
      **Reference Key:** Island, Zone

      | Island | Zone | Price |
      |---|---|---|
      | `West Pier` | A | 9 |
      | `West  Pier` | A | 2 |
      | `West  Pier` | B | 3 |

      ## Return

      The return uses ``§ Routes [Routes.Island: `West Pier`; Routes.Zone: A]``.

      ## Crossing

      The crossing uses ``§ Routes [Routes.Island: `West  Pier`; Routes.Zone: A]``.
      ````

  - **Fixture:** ferry-design-retargeting-a-route \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step's Drafts removing a row of the guide's Routes, adding the row East, and rewriting the section Crossing to refer to the row East \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The crossing still points to the west route." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The crossing still points to the west route.

      ## Design Goals

      **Records:**
        - **Name:** current-crossing-information \
          **Description:** The crossing cites the east route.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read `docs/guide.md § Routes`.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § Routes` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** update-the-published-guide \
          **Goals:**
            - current-crossing-information

          **Description:** The crossing cites the east route.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** crossing-information-updated \
          **What:** `docs/guide.md § Routes`, `docs/guide.md § Crossing` \
          **Why:** The crossing still points to the west route. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** ``docs/guide.md § Routes [Routes.Island: `West  Pier`; Routes.Zone: A]`` \
              **Operation:** remove

            - **Place:** `docs/guide.md § Routes [Routes.Island: East; Routes.Zone: A]` \
              **Operation:** add \
              **Snippet:**

                ```markdown
                | East | A | 4 |
                ```

            - **Place:** `docs/guide.md § Crossing` \
              **Snippet:**

                ```markdown
                ## Crossing

                The crossing uses `§ Routes [Routes.Island: East; Routes.Zone: A]`.
                ```

          **Objectives:**
            - **Name:** current-information-published \
              **Goals:**
                - current-crossing-information

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The crossing cites the east route.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** route-table-broken-reference \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step naming the guide's Routes and Crossing and holding one Draft, which writes Routes with a required Service column, a row East and, in zone A, no West Pier row spelled with two spaces. No Draft writes Crossing \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The crossing still points to the west route." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The crossing still points to the west route.

      ## Design Goals

      **Records:**
        - **Name:** current-crossing-information \
          **Description:** The crossing cites the east route.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read `docs/guide.md § Routes`.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § Routes` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** update-the-published-guide \
          **Goals:**
            - current-crossing-information

          **Description:** The crossing cites the east route.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** crossing-information-updated \
          **What:** `docs/guide.md § Routes`, `docs/guide.md § Crossing` \
          **Why:** The crossing still points to the west route. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § Routes` \
              **Snippet:**

                ```markdown
                ## Routes

                **Table Name:** Routes \
                **Reference Key:** Island, Zone \
                **Required:** Price, Service

                | Island | Zone | Price | Service |
                |---|---|---|---|
                | `West Pier` | A | 9 | daily |
                | `West  Pier` | B | 3 | daily |
                | East | A | 4 | daily |
                ```

          **Objectives:**
            - **Name:** current-information-published \
              **Goals:**
                - current-crossing-information

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The crossing cites the east route.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** route-table-repaired-reference \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step holding two Drafts: one writes Routes with a required Service column, a row East and, in zone A, no West Pier row spelled with two spaces, and the other writes Crossing to refer to the row East in zone A \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The crossing still points to the west route." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The crossing still points to the west route.

      ## Design Goals

      **Records:**
        - **Name:** current-crossing-information \
          **Description:** The crossing cites the east route.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read `docs/guide.md § Routes`.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § Routes` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** update-the-published-guide \
          **Goals:**
            - current-crossing-information

          **Description:** The crossing cites the east route.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** crossing-information-updated \
          **What:** `docs/guide.md § Routes`, `docs/guide.md § Crossing` \
          **Why:** The crossing still points to the west route. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § Routes` \
              **Snippet:**

                ```markdown
                ## Routes

                **Table Name:** Routes \
                **Reference Key:** Island, Zone \
                **Required:** Price, Service

                | Island | Zone | Price | Service |
                |---|---|---|---|
                | `West Pier` | A | 9 | daily |
                | `West  Pier` | B | 3 | daily |
                | East | A | 4 | daily |
                ```

            - **Place:** `docs/guide.md § Crossing` \
              **Snippet:**

                ```markdown
                ## Crossing

                The crossing uses `§ Routes [Routes.Island: East; Routes.Zone: A]`.
                ```

          **Objectives:**
            - **Name:** current-information-published \
              **Goals:**
                - current-crossing-information

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The crossing cites the east route.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-removing-a-malformed-route-key \
    **Holds:** a design in progress whose one Draft removes a route of the guide, its Place's selector giving the Island, the Zone and then a part with a value and no name \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The crossing still points to the west route." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The crossing still points to the west route.

      ## Design Goals

      **Records:**
        - **Name:** current-crossing-information \
          **Description:** The crossing cites the east route.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read `docs/guide.md § Routes`.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § Routes` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** update-the-published-guide \
          **Goals:**
            - current-crossing-information

          **Description:** The crossing cites the east route.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** crossing-information-updated \
          **What:** `docs/guide.md § Routes` \
          **Why:** The crossing still points to the west route. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** ``docs/guide.md § Routes [Routes.Island: `West  Pier`; Routes.Zone: A; : stray]`` \
              **Operation:** remove

          **Objectives:**
            - **Name:** current-information-published \
              **Goals:**
                - current-crossing-information

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The crossing cites the east route.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** fare-clock-reference \
    **Holds:** a clock entry referring to the sold at fact in the fare schedule \
    **Snippet:**

      ```markdown
      # Clock

      ## Recorded Time

      The clock displays `docs/fares.md § Facts [Name: sold at]`.
      ```

  - **Fixture:** ferry-design-editing-facts \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step's three keyed Drafts of the fare facts replacing the fact fare, adding the fact harbor and removing the fact sold at \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The published fare facts need an updated definition." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The published fare facts need an updated definition.

      ## Design Goals

      **Records:**
        - **Name:** current-crossing-information \
          **Description:** The fare facts give the current definition.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read `docs/fares.md § Facts`.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/fares.md § Facts` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** update-the-published-guide \
          **Goals:**
            - current-crossing-information

          **Description:** The fare facts give the current definition.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** crossing-information-updated \
          **What:** `docs/fares.md § Facts` \
          **Why:** The published fare facts need an updated definition. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/fares.md § Facts [Name: fare]` \
              **Operation:** replace \
              **Snippet:**

                ```markdown
                  - **Name:** fare \
                    **Type:** number \
                    **Means:** the price of a crossing
                ```

            - **Place:** `docs/fares.md § Facts [Name: harbor]` \
              **Operation:** add \
              **Snippet:**

                ```markdown
                  - **Name:** harbor \
                    **Type:** string \
                    **Means:** where the ferry docks
                ```

            - **Place:** `docs/fares.md § Facts [Name: sold at]` \
              **Operation:** remove

          **Objectives:**
            - **Name:** current-information-published \
              **Goals:**
                - current-crossing-information

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The fare facts give the current definition.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-adding-existing-fact \
    **Holds:** a step declaring an addition for the existing fare fact \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The published fare facts need an updated definition." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The published fare facts need an updated definition.

      ## Design Goals

      **Records:**
        - **Name:** current-crossing-information \
          **Description:** The fare facts give the current definition.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read `docs/fares.md § Facts`.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/fares.md § Facts` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** update-the-published-guide \
          **Goals:**
            - current-crossing-information

          **Description:** The fare facts give the current definition.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - current-crossing-information

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** crossing-information-updated \
          **What:** `docs/fares.md § Facts` \
          **Why:** The published fare facts need an updated definition. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/fares.md § Facts [Name: fare]` \
              **Operation:** add \
              **Snippet:**

                ```markdown
                  - **Name:** fare \
                    **Type:** number \
                    **Means:** the price of a crossing
                ```

          **Objectives:**
            - **Name:** current-information-published \
              **Goals:**
                - current-crossing-information

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The fare facts give the current definition.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-not-started \
    **Holds:** the design ferry-times-in-the-guide not yet started: its goals, each part of its frame and its steps not yet stated or drafted, and no log \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Status:** not-started \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      Not yet stated.

      ## The Design Frame

      ### Scope

      Not yet stated.

      ### Assessed Areas

      Not yet stated.

      ### Approach

      Not yet stated.

      ### Frame Outcomes

      Not yet stated.

      ## Design Plan Steps

      Not yet drafted.

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-drafted \
    **Holds:** the unstamped design ferry-times-in-the-guide in progress at version 1.0.1. The guide `names the ferry without saying when it runs`. Its frame covers a visitor planning a crossing and finding current times in the guide. The step stating the times in the guide’s ferry section links its Objective section-gives-the-first-and-last-crossing to the goal guide-says-when-the-ferry-runs and the Frame Outcome crossing-planned-from-the-guide. The log records entered, goals-agreed and plan-change. \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-naming-words-too-long-for-a-file \
    **Holds:** the design ferry-design-drafted holds, but its one step's What is a run of words longer than any file system lets a file name be \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon the ferry leaves at noon` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-drafted-leaving-out-its-version-its-problem-reworded \
    **Holds:** the design ferry-times-in-the-guide in progress, its header holding no Version, its purpose saying the guide gives no times \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry and gives no times.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-drafted-leaving-out-its-version \
    **Holds:** the design ferry-times-in-the-guide in progress, its header holding no Version, its purpose saying the guide names the ferry without saying when it runs \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-drafted-its-problem-reworded-at-a-later-version \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.2, its one step stating the times in the guide’s ferry section, its purpose saying the guide gives no times \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.2 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry and gives no times.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-change-2 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.2

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-drafted-its-problem-reworded \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step stating the times in the guide’s ferry section, its purpose saying the guide gives no times \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry and gives no times.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-quoting-parts-of-a-design \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, a fenced block before its sections quoting headings a design holds, and a Status and a Scope written again at its end \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ~~~text
      ## Purpose
      ### Assessed Areas
      ### Question Links
      ~~~

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.

      **Status:** applying \
      **Scope:** none
      ```

  - **Fixture:** first-observation-from-proposal-review \
    **Holds:** a first kept observation from the independent proposal review before the frame is agreed \
    **Snippet:**

      ```markdown
      ## Kept Observations

      **Records:**
        - **Name:** cafe-hours-stale \
          **Source:** independent-review-1 \
          **Description:** The guide gives the quay cafe's hours of an earlier season. \
          **Recommended Triage:** ignored \
          **Recommendation Reason:** The hours bear on no crossing.
      ```

  - **Fixture:** first-kept-observation \
    **Holds:** a design's Kept Observations section holding one observation, of the quay cafe's hours, its triage open \
    **Snippet:**

      ```markdown
      ## Kept Observations

      **Records:**
        - **Name:** cafe-hours-stale \
          **Source:** frame-agreed-1 \
          **Description:** The guide gives the quay cafe's hours of an earlier season. \
          **Recommended Triage:** ignored \
          **Recommendation Reason:** The hours bear on no crossing.
      ```

  - **Fixture:** ferry-design-agreed-undrafted \
    **Holds:** the ferry design at 1.0.0 with both agreements recorded and drafting still open, its log opening with the history-started entry of a new design, with no design dependencies and no validation stamp \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.0 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      Not yet drafted.

      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-approved \
    **Holds:** the design ferry-times-in-the-guide approved at version 1.0.1, its Validated a stamp current with its content, and a log of four entries: entered, goals-agreed, plan-change and plan-approval \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-approved-its-stamp-to-be-filled \
    **Holds:** the design ferry-times-in-the-guide approved at version 1.0.1, its Validated a time and STAMP, which a test fills, and a log of four entries: entered, goals-agreed, plan-change and plan-approval \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-10-01T09:00:00Z STAMP

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-approved-researched \
    **Holds:** the design ferry-times-in-the-guide approved at version 1.0.1, its Validated a stamp current with its content, and a log of five entries: entered, goals-agreed, a handed-off-judgment naming its first research report, plan-change and plan-approval \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:37bf62cecc4e9b72

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-approved-researched-creating-under-the-tides \
    **Holds:** the design ferry-times-in-the-guide approved at version 1.0.1, its Validated a stamp current with its content, and a log of five entries: entered, goals-agreed, a handed-off-judgment naming its first research report, plan-change and plan-approval, its step naming the tides folder as created under beside the guide \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:3b42177b883268f7

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry`; `docs/tides/` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-edited-since-its-stamp \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, its log of six entries: entered, goals-agreed, a handed-off-judgment naming its first research report, plan-change, plan-approval and apply, and its Validated a stamp taken before its Purpose gained the words "or from where" \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:37bf62cecc4e9b72

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs, or from where.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-holding-a-field-out-of-its-form \
    **Holds:** the design ferry-times-in-the-guide in progress with no log, its header holding a field Reviewed By beside its own \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Reviewed By:** nobody \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-holding-a-target \
    **Holds:** the design ferry-times-in-the-guide in progress with no log, its header holding a Target field naming the guide \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Target:** `docs/guide.md` \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-citing-a-heading-standing-nowhere \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, a log of three entries, its Purpose referring to a section The Harbor of the guide in place of The Ferry \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Harbor` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-targeting-a-canon-file \
    **Holds:** the design ferry-times-in-the-guide whose Scope is documentation in progress at version 1.0.1, its one step naming the guide and the canon's file specs/methodology/code.md \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry`; `specs/methodology/code.md` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-targeting-a-working-file \
    **Holds:** the design ferry-times-in-the-guide whose Scope is documentation in progress at version 1.0.1, its one step naming the guide’s ferry section and the working file .ai/follow-ups.md \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry`; `.ai/follow-ups.md` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** application-design-targeting-the-architecture \
    **Holds:** the header of the design ferry-times-in-the-guide whose Scope is application-specs in progress at version 1.0.1, and its one step, naming the overview specs/architecture.md \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The overview never says when the ferry runs." \
      **Scope:** application-specs \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `specs/architecture.md` \
          **Why:** The overview names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** ferry-time-listed \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The overview gives the ferry departure time.
      ```

  - **Fixture:** canon-design-targeting-the-index \
    **Holds:** the header of the design ferry-times-in-the-guide whose Scope is canon-specs in progress at version 1.0.1, and its one step, naming the index specs/index.md \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The index never says when the ferry runs." \
      **Scope:** canon-specs \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `specs/index.md` \
          **Why:** The index names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** ferry-time-listed \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The index gives the ferry departure time.
      ```

  - **Fixture:** code-design-drafted \
    **Holds:** the design code-design whose Scope is code in progress at version 1.0.1, its one Assessed Area and its one step's What each `src/ferry.py`, its reports under the implementation skill's working files, and a log of three entries \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** code-design \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** code \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `src/ferry.py` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/implement-specs/code-design/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `src/ferry.py` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** code-design-changing-a-root-file \
    **Holds:** the design code-design whose Scope is code in progress at version 1.0.1, its one Assessed Area and its one step's What each `Dockerfile`, its reports under the implementation skill's working files, and a log of three entries \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** code-design \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** code \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `Dockerfile` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/implement-specs/code-design/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `Dockerfile` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-of-an-older-form \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1 as an older form wrote it: no Scope field, a Depends On field naming quay-rebuilt in place of Depends On Designs, and its goals a sentence of prose with no records \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Spawned By:** none \
      **Depends On:** quay-rebuilt \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      The guide is to say when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** design-holding-no-goals \
    **Holds:** the design no-goals in progress at version 1.0.1, holding no Design Goals section, and a log of three entries \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** no-goals \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/no-goals/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying \
    **Holds:** the design ferry-times-in-the-guide targeting the guide’s ferry section in the documentation scope with Frame Outcome crossing-planned-from-the-guide, applying at version 1.0.1, its Validated a stamp current with its content, and a log of five entries: entered, goals-agreed, plan-change, plan-approval and apply \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** harbor-cited-applying \
    **Holds:** the design harbor-cited applying at version 1.0.1, its Purpose referring to a section The Harbor of the guide, its Validated a stamp current with its content, and a log of five entries ending in apply \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** harbor-cited \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:134c3450c9a97b4a

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Harbor` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/harbor-cited/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-to-the-guide-and-the-tides \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, its one step naming the guide and, as created under, the folder docs/tides/, and a log of five entries ending in apply with no user edit outside the step \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:624bc08b836bd3bb

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry`; `docs/tides/` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-to-the-guide-and-the-tides-noting-a-user-edit \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, its one step naming the guide and, as created under, the folder docs/tides/, and a log of six entries ending in apply and a user-edit naming docs/notes.md \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:624bc08b836bd3bb

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry`; `docs/tides/` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** user-edit-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Places:** `docs/notes.md`

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-its-audit-bypassed \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, a log of six entries ending in apply and an audit-bypass of the specs audit \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** audit-bypass-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Audit:** specs

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-its-audit-run \
    **Holds:** the ferry design applying with a requested, completed and triaged specs audit over documentation, all three entries naming .ai/tmp/audit-specs/ferry.md \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** audit-requested-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/ferry.md \
          **Settled Sub-scopes:** documentation

        - **Entry:** audit-completed-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/ferry.md \
          **Request:** audit-requested-1

        - **Entry:** audit-triaged-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/ferry.md \
          **Request:** audit-requested-1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-again-after-its-audit-bypassed \
    **Holds:** the design ferry-times-in-the-guide applying, a log ending in apply, an audit-bypass of the specs audit, an entered entry for a send-back, a plan-approval and a second apply \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** audit-bypass-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Audit:** specs

        - **Entry:** entered-2 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Design Version:** 1.0.1 \
          **Reason:** sent back

        - **Entry:** plan-approval-2 \
          **Timestamp:** 2026-01-01T00:00:07Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-2 \
          **Timestamp:** 2026-01-01T00:00:08Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-citing-the-guide-in-shorthand \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, a log of three entries, its Purpose referring to the section The Ferry of guide.md by the file's name alone \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-its-goals-frame-and-steps-out-of-their-form \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, its header and its log of five entries ending in apply written as a design's are, and its goals, frame and steps not: a goal record holding no field, a stray line in its Frame Outcome between its Goals and its Description, and a step holding no Objectives \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:c5456e0e88dd3b93

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - the guide says when the ferry runs

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          and the winter timetable, perhaps

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-times-and-fares-drafted \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, with two goals, the guide saying when the ferry runs and what a passenger pays \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

        - **Name:** passenger-fares \
          **Description:** The guide gives passenger fares.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-goal-with-conflicting-bindings \
    **Holds:** a design excerpt with two names for the timetable goal at the same version \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## Name Bindings

      **Records:**
        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.1 \
          **Name:** guide-says-when-the-ferry-runs

        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.1 \
          **Name:** new-timetable

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1
      ```

  - **Fixture:** ferry-design-with-a-rename-in-its-bindings \
    **Holds:** the drafted ferry design whose Name Bindings rename its goal to new-timetable, the goal and each part resting on it still naming guide-says-when-the-ferry-runs \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## Name Bindings

      **Records:**
        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.1 \
          **Name:** guide-says-when-the-ferry-runs

        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.2 \
          **Name:** new-timetable

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-with-a-rename-in-its-bindings-the-name-another-goal-holds \
    **Holds:** the drafted ferry design whose Name Bindings rename its goal to new-timetable, where a second goal already holds that Name \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

        - **Name:** new-timetable \
          **Description:** The guide prints a timetable.

      ## Name Bindings

      **Records:**
        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.1 \
          **Name:** guide-says-when-the-ferry-runs

        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.2 \
          **Name:** new-timetable

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-with-a-rename-in-its-bindings-its-status-no-state \
    **Holds:** the drafted ferry design whose Name Bindings rename its goal to new-timetable, its plan still naming guide-says-when-the-ferry-runs, and its Status draftish, which is no state \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** draftish \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## Name Bindings

      **Records:**
        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.1 \
          **Name:** guide-says-when-the-ferry-runs

        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.2 \
          **Name:** new-timetable

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-with-a-rename-in-its-bindings-beside-another-designs-goal \
    **Holds:** the drafted ferry design whose Name Bindings rename its goal to new-timetable, its plan still naming guide-says-when-the-ferry-runs, and its Out of Scope referring to its own goal by path and by section, and the goal of that name of another design \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## Name Bindings

      **Records:**
        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.1 \
          **Name:** guide-says-when-the-ferry-runs

        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.2 \
          **Name:** new-timetable

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      - **The winter ferry.** `.ai/plans/design-specs/winter-ferry.md § Design Goals [Name: guide-says-when-the-ferry-runs]` takes it, beside this design's `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Goals [Name: guide-says-when-the-ferry-runs]`, its `§ Design Goals [Name: guide-says-when-the-ferry-runs]`.
      ```

  - **Fixture:** ferry-design-with-renamed-timetable \
    **Holds:** the drafted ferry design whose Name Bindings rename its goal to new-timetable, the goal and each part resting on it already naming new-timetable \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** new-timetable \
          **Description:** The guide says when the ferry runs.

      ## Name Bindings

      **Records:**
        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.1 \
          **Name:** guide-says-when-the-ferry-runs

        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.2 \
          **Name:** new-timetable

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - new-timetable

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - new-timetable

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - new-timetable

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - new-timetable

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-with-renamed-timetable-beside-another-designs-goal \
    **Holds:** the drafted ferry design with its goal renamed new-timetable throughout, its Out of Scope referring to its own goal by path and by section, and another design's goal guide-says-when-the-ferry-runs \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** new-timetable \
          **Description:** The guide says when the ferry runs.

      ## Name Bindings

      **Records:**
        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.1 \
          **Name:** guide-says-when-the-ferry-runs

        - **Record:** timetable \
          **Kind:** goal \
          **From:** 1.0.2 \
          **Name:** new-timetable

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - new-timetable

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - new-timetable

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - new-timetable

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - new-timetable

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      - **The winter ferry.** `.ai/plans/design-specs/winter-ferry.md § Design Goals [Name: guide-says-when-the-ferry-runs]` takes it, beside this design's `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Goals [Name: new-timetable]`, its `§ Design Goals [Name: new-timetable]`.
      ```

  - **Fixture:** ferry-objective-renamed-in-its-bindings \
    **Holds:** a design's Name Bindings renaming the step Objective opening-hours to opening-times, and one step whose Objective, and the Draft beneath it, still read opening-hours. Its Out of Scope refers to the Objective by its old name \
    **Snippet:**

      ~~~markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Status:** in-progress

      ## Name Bindings

      **Records:**
        - **Record:** hours \
          **Kind:** objective \
          **From:** 1.0.0 \
          **Name:** opening-hours

        - **Record:** hours \
          **Kind:** objective \
          **From:** 1.0.1 \
          **Name:** opening-times

      ## Design Plan Steps

      **Records:**
        - **Name:** hours-stated \
          **Objectives:**
            - **Name:** opening-hours \
              **State:** The guide gives the opening-hours of the kiosk.

          **Drafts:**
            - **Place:** `docs/guide.md § Kiosk` \
              **Snippet:**

                ```markdown
                - **Name:** opening-hours
                ```

      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Design Version:** 1.0.0

      ## Out of Scope

      - **The ticket office.** Its hours stay as they are (`§ Design Plan Steps [Step Objectives.Name: opening-hours]`).
      ~~~

  - **Fixture:** ferry-objective-renamed-throughout \
    **Holds:** the design of ferry-objective-renamed-in-its-bindings once the rename is written: the Objective's own Name and the reference in Out of Scope read opening-times. The State's words and the Draft still read opening-hours \
    **Snippet:**

      ~~~markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Status:** in-progress

      ## Name Bindings

      **Records:**
        - **Record:** hours \
          **Kind:** objective \
          **From:** 1.0.0 \
          **Name:** opening-hours

        - **Record:** hours \
          **Kind:** objective \
          **From:** 1.0.1 \
          **Name:** opening-times

      ## Design Plan Steps

      **Records:**
        - **Name:** hours-stated \
          **Objectives:**
            - **Name:** opening-times \
              **State:** The guide gives the opening-hours of the kiosk.

          **Drafts:**
            - **Place:** `docs/guide.md § Kiosk` \
              **Snippet:**

                ```markdown
                - **Name:** opening-hours
                ```

      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Design Version:** 1.0.0

      ## Out of Scope

      - **The ticket office.** Its hours stay as they are (`§ Design Plan Steps [Step Objectives.Name: opening-times]`).
      ~~~

  - **Fixture:** ferry-scope-item-handed-to-a-design \
    **Holds:** a design with one Out of Scope item, which names the steer approving it and names by path the design in a plans folder its work goes to \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Steering Decisions

      **Records:**
        - **Name:** winter-left-out \
          **Changes:** Out of Scope item

      ## Out of Scope

      - **The winter ferry.** Its times are handed on to `.ai/plans/design-specs/quay-rebuilt.md` (`§ Steering Decisions [Name: winter-left-out]`).
      ```

  - **Fixture:** ferry-scope-item-handed-to-a-follow-up \
    **Holds:** a design with one Out of Scope item, which names the steer approving it and names by path the list of follow-ups its work goes to \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Steering Decisions

      **Records:**
        - **Name:** winter-left-out \
          **Changes:** Out of Scope item

      ## Out of Scope

      - **The winter ferry.** Its times are logged in `.ai/follow-ups.md` (`§ Steering Decisions [Name: winter-left-out]`).
      ```

  - **Fixture:** ferry-scope-item-citing-a-report \
    **Holds:** a design with one Out of Scope item, which names the steer approving it and names by path a report in the design's folder, where no work goes \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Steering Decisions

      **Records:**
        - **Name:** winter-left-out \
          **Changes:** Out of Scope item

      ## Out of Scope

      - **The winter ferry.** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` found its times missing (`§ Steering Decisions [Name: winter-left-out]`).
      ```

  - **Fixture:** ferry-scope-item-citing-its-own-steer-by-path \
    **Holds:** a design with one Out of Scope item, which cites by the design's own path the steer approving it \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Steering Decisions

      **Records:**
        - **Name:** winter-left-out \
          **Changes:** Out of Scope item

      ## Out of Scope

      - **The winter ferry.** Its times stand elsewhere (`.ai/plans/design-specs/ferry-times-in-the-guide.md § Steering Decisions [Name: winter-left-out]`).
      ```

  - **Fixture:** ferry-scope-item-naming-two-designs \
    **Holds:** a design with one Out of Scope item, which names the steer approving it and names by path two designs in a plans folder \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Steering Decisions

      **Records:**
        - **Name:** winter-left-out \
          **Changes:** Out of Scope item

      ## Out of Scope

      - **The winter ferry.** Its times go to `.ai/plans/design-specs/quay-rebuilt.md` or `.ai/plans/design-specs/pier-closed.md` (`§ Steering Decisions [Name: winter-left-out]`).
      ```

  - **Fixture:** ferry-step-with-goal-source \
    **Holds:** a design approved whose one step and one Assessed Area name the section The Ferry of `docs/guide.md`, the area's one Assessment referring to its goal's report in a field Report \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:267e047e4d903116

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-step-with-goal-source-in-two-reports \
    **Holds:** a design approved whose one step and one Assessed Area name the section The Ferry of `docs/guide.md`, the area's one Assessment referring to two reports in a Reports list \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:213358c84e1f4d66

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Reports:**
                - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`
                - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/2.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** areas-citing-one-report \
    **Holds:** the body of an Assessed Areas section, its area's Assessment referring to its report in the historical singular Report \
    **Snippet:**

      ```markdown
      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`
      ```

  - **Fixture:** areas-listing-one-report \
    **Holds:** the body of an Assessed Areas section, its area's Assessment referring to one report in a Reports list \
    **Snippet:**

      ```markdown
      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Reports:**
                - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`
      ```

  - **Fixture:** areas-listing-two-reports \
    **Holds:** the body of an Assessed Areas section, its area's Assessment referring to two reports in a Reports list \
    **Snippet:**

      ```markdown
      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Reports:**
                - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`
                - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/2.md`
      ```

  - **Fixture:** areas-citing-no-report \
    **Holds:** the body of an Assessed Areas section, its area's Assessment writing its Reports as none \
    **Snippet:**

      ```markdown
      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Reports:** none
      ```

  - **Fixture:** areas-listing-a-report-in-prose \
    **Holds:** the body of an Assessed Areas section, the second report of its area's Assessment written in prose and no path \
    **Snippet:**

      ```markdown
      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Reports:**
                - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`
                - the second report
      ```

  - **Fixture:** areas-citing-evidence-in-place-of-a-report \
    **Holds:** the body of an Assessed Areas section, its area's Assessment holding an Evidence field in place of a report \
    **Snippet:**

      ```markdown
      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Evidence:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`
      ```

  - **Fixture:** guide-step-with-ferry-source \
    **Holds:** an approved design naming the whole island guide in its step with goal-specific evidence confined to the ferry section \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:bc1e40ccde8fb646

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-drafting-a-constraints-keeper \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, two steps: one whose Draft drafts the Constraint's definition whole, its Place `specs/methodology/modeling-constructs.md § Constructs § Constraint`, a table of fields adding a field Keeper and a Column | Holds table adding a column `Keeper`; and one whose Drafts create the guide's sections Crossing Rules, holding a Constraint whose Keeper field and Keeper column follow that Draft, and Facts \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** constraints-keepers \
          **What:** `specs/methodology/modeling-constructs.md § Constructs § Constraint` \
          **Why:** A rule of the crossings has no one keeping it. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `specs/methodology/modeling-constructs.md § Constructs § Constraint` \
              **Snippet:**

                ```markdown
                ### Constraint

                **Extends:** `§ Constructs § Tabular Construct` \
                **Implements:**
                  - `§ Constructs § Declared Construct`
                  - `§ Constructs § Configured Construct`
                  - `§ Constructs § Keyed Construct`

                **Reference Key:** Name \
                **Locator:** a rule, a row of its table matched by its Name column, its keys kept in one place, so a citation writes its key alone, `[Name: …]`

                | Field | Required | Default Value | Values | Holds |
                |---|---|---|---|---|
                | Reads | false | none | text | the facts it reads from elsewhere |
                | Keeper | false | none | text | who keeps the rule |

                | Column | Holds |
                |---|---|
                | `Name` | the rule's name |
                | `Constraint` | the rule |
                | `Applies To` | when it holds |
                | `Enforced By` | what makes it hold |
                | `Keeper` | who keeps it |
                ```

          **Objectives:**
            - **Name:** each-rule-kept \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** Each rule of the crossings names who keeps it.

        - **Name:** crossing-rules-kept \
          **What:** `docs/guide.md` \
          **Why:** The crossings hold rules the guide never states. \
          **Depends On Steps:**
            - constraints-keepers

          **Drafts:**
            - **Place:** `docs/guide.md § Crossing Rules` \
              **Snippet:**

                ```markdown
                ## Crossing Rules

                What holds of every ferry crossing.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint` \
                **Keeper:** the harbour master

                | Constraint | Applies To | Enforced By | Keeper |
                |---|---|---|---|
                | every c in crossings satisfies c.seats > 0 | always | nothing: the timetable is set by hand, and the harbour master reads it each spring | the harbour master |
                ```

            - **Place:** `docs/guide.md § Facts` \
              **Snippet:**

                ```markdown
                ## Facts

                **Records:**
                  - **Name:** crossings \
                    **Type:** list<context<seats: number>> \
                    **Means:** the day's crossings, each with the seats it offers
                ```

          **Objectives:**
            - **Name:** crossing-rules-stated \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide states what holds of every crossing, and who keeps it.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-a-constraints-keeper-using-a-warden \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, two steps: one whose Draft adds a field Keeper and a column `Keeper` to the Constraint's definition, and one whose Drafts create the guide's sections Crossing Rules and Facts, the Constraint in Crossing Rules giving a field Warden and a column Warden, which neither its first step's Draft nor the specs give \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** constraints-keepers \
          **What:** `specs/methodology/modeling-constructs.md § Constructs § Constraint` \
          **Why:** A rule of the crossings has no one keeping it. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `specs/methodology/modeling-constructs.md § Constructs § Constraint` \
              **Snippet:**

                ```markdown
                ### Constraint

                **Extends:** `§ Constructs § Tabular Construct` \
                **Implements:**
                  - `§ Constructs § Declared Construct`
                  - `§ Constructs § Configured Construct`
                  - `§ Constructs § Keyed Construct`

                **Reference Key:** Name \
                **Locator:** a rule, a row of its table matched by its Name column, its keys kept in one place, so a citation writes its key alone, `[Name: …]`

                | Field | Required | Default Value | Values | Holds |
                |---|---|---|---|---|
                | Reads | false | none | text | the facts it reads from elsewhere |
                | Keeper | false | none | text | who keeps the rule |

                | Column | Holds |
                |---|---|
                | `Name` | the rule's name |
                | `Constraint` | the rule |
                | `Applies To` | when it holds |
                | `Enforced By` | what makes it hold |
                | `Keeper` | who keeps it |
                ```

          **Objectives:**
            - **Name:** each-rule-kept \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** Each rule of the crossings names who keeps it.

        - **Name:** crossing-rules-kept \
          **What:** `docs/guide.md` \
          **Why:** The crossings hold rules the guide never states. \
          **Depends On Steps:**
            - constraints-keepers

          **Drafts:**
            - **Place:** `docs/guide.md § Crossing Rules` \
              **Snippet:**

                ```markdown
                ## Crossing Rules

                What holds of every ferry crossing.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint` \
                **Warden:** the harbour master

                | Constraint | Applies To | Enforced By | Warden |
                |---|---|---|---|
                | every c in crossings satisfies c.seats > 0 | always | nothing: the timetable is set by hand, and the harbour master reads it each spring | the harbour master |
                ```

            - **Place:** `docs/guide.md § Facts` \
              **Snippet:**

                ```markdown
                ## Facts

                **Records:**
                  - **Name:** crossings \
                    **Type:** list<context<seats: number>> \
                    **Means:** the day's crossings, each with the seats it offers
                ```

          **Objectives:**
            - **Name:** crossing-rules-stated \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide states what holds of every crossing, and who keeps it.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-the-tides \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its steps naming `docs/guide.md` and `docs/tides/`, and two steps: one whose Drafts create a section Crossing Times beneath The Ferry in the guide and the file `docs/tides/tables.md`, its section Tide Tables, and one whose Draft creates a section Planning a Crossing beneath The Ferry referring to the section Crossing Times beneath The Ferry of `docs/guide.md` and the section Tide Tables of `docs/tides/tables.md`, a file the project does not hold \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** times-and-tides-drafted \
          **What:** `docs/guide.md § The Ferry`; `docs/tides/` \
          **Why:** The guide gives no crossing times and no tides. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry § Crossing Times` \
              **Snippet:**

                ```markdown
                ### Crossing Times

                The first crossing leaves at seven, and the last at six.
                ```

            - **Place:** `docs/tides/tables.md` \
              **Snippet:**

                ```markdown
                ## Tide Tables

                High water at the north quay comes twice a day.
                ```

          **Objectives:**
            - **Name:** times-and-tides-given \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide gives the crossing times, and the tides in a file of their own.

        - **Name:** crossing-planned \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The guide does not tell a visitor how to plan a crossing. \
          **Depends On Steps:**
            - times-and-tides-drafted

          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry § Planning a Crossing` \
              **Snippet:**

                ```markdown
                ### Planning a Crossing

                A visitor reads `docs/guide.md § The Ferry § Crossing Times` for when the ferry leaves, and `docs/tides/tables.md § Tide Tables` for high water.
                ```

          **Objectives:**
            - **Name:** crossing-planned-from-both \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide tells a visitor where to read the crossing times and the tides.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-the-tides-citing-low-water \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, two steps: one whose Drafts create a section Crossing Times in the guide and the file `docs/tides/tables.md`, and one whose Draft of a section Planning a Crossing refers to both and also the section Low Water of `docs/tides/tables.md`, a heading no Draft creates \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** times-and-tides-drafted \
          **What:** `docs/guide.md § The Ferry`; `docs/tides/` \
          **Why:** The guide gives no crossing times and no tides. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry § Crossing Times` \
              **Snippet:**

                ```markdown
                ### Crossing Times

                The first crossing leaves at seven, and the last at six.
                ```

            - **Place:** `docs/tides/tables.md` \
              **Snippet:**

                ```markdown
                ## Tide Tables

                High water at the north quay comes twice a day.
                ```

          **Objectives:**
            - **Name:** times-and-tides-given \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide gives the crossing times, and the tides in a file of their own.

        - **Name:** crossing-planned \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The guide does not tell a visitor how to plan a crossing. \
          **Depends On Steps:**
            - times-and-tides-drafted

          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry § Planning a Crossing` \
              **Snippet:**

                ```markdown
                ### Planning a Crossing

                A visitor reads `docs/guide.md § The Ferry § Crossing Times` for when the ferry leaves, and `docs/tides/tables.md § Tide Tables` for high water. Low water is given in `docs/tides/tables.md § Low Water`.
                ```

          **Objectives:**
            - **Name:** crossing-planned-from-both \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide tells a visitor where to read the crossing times and the tides.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** design-drafting-a-fixture-catalog-quote \
    **Holds:** a design whose one step drafts a synthetic harbor notice and its row in the fixtures' `index.md`, which quotes the notice's reference to the section Invented Harbor of `docs/guide.md` and refers to the section The Ferry of `docs/guide.md` \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Design Plan Steps

      **Records:**
        - **Name:** describe-the-harbor-input \
          **What:** `tests/spec-of-record/fixtures/` \
          **Why:** A reader of the catalog needs to distinguish the sample heading from the guide section that actually governs it. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/harbor-input.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** harbor-input \
                    **Holds:** a synthetic harbor notice \
                    **Snippet:**

                      ```markdown
                      The notice points sailors to `docs/guide.md § Invented Harbor`.
                      ```
                ````

            - **Place:** `tests/spec-of-record/fixtures/index.md` \
              **Snippet:**

                ```markdown
                # The Script Tests' Fixtures

                **Reference Key:** File \
                **Required:** Description

                | File | Description |
                |---|---|
                | `harbor-input.md` | A notice quoting `docs/guide.md § Invented Harbor`, used under `docs/guide.md § The Ferry`. |
                ```

          **Objectives:**
            - **Name:** describe-the-example
      `````

  - **Fixture:** design-drafting-a-catalog-with-a-malformed-sibling \
    **Holds:** a design whose one step drafts `harbor-input.md`, a quoted notice beside a record lacking its Snippet, and the fixtures' `index.md`, whose row quotes the section Invented Harbor of `docs/guide.md` and refers to the section The Ferry of `docs/guide.md` \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Design Plan Steps

      **Records:**
        - **Name:** describe-the-harbor-input \
          **What:** `tests/spec-of-record/fixtures/` \
          **Why:** A reader of the catalog needs to distinguish the sample heading from the guide section that actually governs it. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/harbor-input.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** harbor-input \
                    **Holds:** a synthetic harbor notice \
                    **Snippet:**

                      ```markdown
                      The notice points sailors to `docs/guide.md § Invented Harbor`.
                      ```

                  - **Fixture:** unfinished-notice \
                    **Holds:** a record missing its Snippet
                ````

            - **Place:** `tests/spec-of-record/fixtures/index.md` \
              **Snippet:**

                ```markdown
                # The Script Tests' Fixtures

                **Reference Key:** File \
                **Required:** Description

                | File | Description |
                |---|---|
                | `harbor-input.md` | A notice quoting `docs/guide.md § Invented Harbor`, used under `docs/guide.md § The Ferry`. |
                ```

          **Objectives:**
            - **Name:** describe-the-example
      `````

  - **Fixture:** applying-design-creating-a-quoted-fixture \
    **Holds:** a design applying, its one step's Drafts creating a fixture file `harbor-input.md` and its `index.md`, the index's row quoting the reference the fixture's text holds and referring to the section The Ferry of `docs/guide.md` \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Status:** applying

      ## Design Plan Steps

      **Records:**
        - **Name:** describe-the-harbor-input \
          **What:** `tests/spec-of-record/fixtures/` \
          **Why:** A reader of the catalog needs to distinguish the sample heading from the guide section that actually governs it. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/harbor-input.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** harbor-input \
                    **Holds:** a synthetic harbor notice \
                    **Snippet:**

                      ```markdown
                      The notice points sailors to `docs/guide.md § Invented Harbor`.
                      ```
                ````

            - **Place:** `tests/spec-of-record/fixtures/index.md` \
              **Snippet:**

                ```markdown
                # The Script Tests' Fixtures

                **Reference Key:** File \
                **Required:** Description

                | File | Description |
                |---|---|
                | `harbor-input.md` | A notice quoting `docs/guide.md § Invented Harbor`, used under `docs/guide.md § The Ferry`. |
                ```

          **Objectives:**
            - **Name:** describe-the-example
      `````

  - **Fixture:** in-progress-design-creating-a-fixture-file \
    **Holds:** a design in progress, its one step's Drafts creating a fixture file `harbor-input.md` and its `index.md`, neither referring to a file \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Status:** in-progress

      ## Design Plan Steps

      **Records:**
        - **Name:** describe-the-harbor-input \
          **What:** `tests/spec-of-record/fixtures/` \
          **Why:** The tests hold no harbor notice. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/harbor-input.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** harbor-input \
                    **Holds:** a synthetic harbor notice \
                    **Snippet:**

                      ```markdown
                      The harbor opens at dawn.
                      ```
                ````

            - **Place:** `tests/spec-of-record/fixtures/index.md` \
              **Snippet:**

                ```markdown
                # The Script Tests' Fixtures

                **Reference Key:** File \
                **Required:** Description

                | File | Description |
                |---|---|
                | `harbor-input.md` | A harbor notice |
                ```

          **Objectives:**
            - **Name:** describe-the-example
      `````

  - **Fixture:** design-drafting-fixture-inputs \
    **Holds:** a design excerpt referring to The Ferry and drafting a fixture record with an invented heading and reference inside its Snippet \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Purpose

      See `docs/guide.md § The Ferry`.

      ## Design Plan Steps

      **Records:**
        - **Name:** write-the-input \
          **What:** `tests/spec-of-record/fixtures/guide.md` \
          **Why:** The ferry case needs an input. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/guide.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** island-stops \
                    **Holds:** a guide to a harbor \
                    **Snippet:**

                      ~~~~markdown
                      # Invented Harbor

                      See `docs/guide.md § Invented Harbor`.
                      ~~~~
                ````

          **Objectives:**
            - **Name:** ferry-case-visible
      `````

  - **Fixture:** design-drafting-fixture-outer-citations \
    **Holds:** a design excerpt referring to Invented Harbor in its prose and fixture description, Low Water in an ordinary Draft of The Ferry, and Invented Harbor inside its fixture Snippet \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Purpose

      See `docs/guide.md § Invented Harbor`.

      ## Design Plan Steps

      **Records:**
        - **Name:** write-the-input \
          **What:** `tests/spec-of-record/fixtures/guide.md`; `docs/guide.md § The Ferry` \
          **Why:** The ferry case needs an input. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/guide.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** island-stops \
                    **Holds:** a guide citing `docs/guide.md § Invented Harbor` \
                    **Snippet:**

                      ~~~~markdown
                      # Invented Harbor

                      See `docs/guide.md § Invented Harbor`.
                      ~~~~
                ````

            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry

                `docs/guide.md § Low Water`
                ```

          **Objectives:**
            - **Name:** ferry-case-visible
      `````

  - **Fixture:** design-drafting-fixture-malformed \
    **Holds:** a design excerpt drafting a fixture record whose block, holding an invented heading and a reference to it, stands under a field Source, the record having no Snippet \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Design Plan Steps

      **Records:**
        - **Name:** write-the-input \
          **What:** `tests/spec-of-record/fixtures/guide.md` \
          **Why:** The ferry case needs an input. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/guide.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** island-stops \
                    **Holds:** a guide to a harbor \
                    **Source:**

                      ~~~~markdown
                      # Invented Harbor

                      See `docs/guide.md § Invented Harbor`.
                      ~~~~
                ````

          **Objectives:**
            - **Name:** ferry-case-visible
      `````

  - **Fixture:** design-drafting-fixture-unclosed \
    **Holds:** a design excerpt whose Draft holds a fixture with an unclosed tilde fence, a reference to the section Invented Harbor of `docs/guide.md` within it \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Design Plan Steps

      **Records:**
        - **Name:** write-the-input \
          **What:** `tests/spec-of-record/fixtures/guide.md` \
          **Why:** The ferry case needs an input. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/guide.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** island-stops \
                    **Holds:** a guide to a harbor \
                    **Snippet:**

                      ~~~~markdown
                      # Invented Harbor

                      See `docs/guide.md § Invented Harbor`.
                ````

          **Objectives:**
            - **Name:** ferry-case-visible
      `````

  - **Fixture:** design-drafting-fixture-description \
    **Holds:** a design excerpt referring to an invented heading in its fixture description and again inside its fixture Snippet \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Design Plan Steps

      **Records:**
        - **Name:** write-the-input \
          **What:** `tests/spec-of-record/fixtures/guide.md` \
          **Why:** The ferry case needs an input. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/guide.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** island-stops \
                    **Holds:** a guide citing `docs/guide.md § Invented Harbor` \
                    **Snippet:**

                      ~~~~markdown
                      # Invented Harbor

                      See `docs/guide.md § Invented Harbor`.
                      ~~~~
                ````

          **Objectives:**
            - **Name:** ferry-case-visible
      `````

  - **Fixture:** design-drafting-fixture-before-an-ordinary-reference \
    **Holds:** a design excerpt drafting a fixture record with an invented heading and reference inside its Snippet, followed by an ordinary Draft of The Ferry referring to that same heading \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Design Plan Steps

      **Records:**
        - **Name:** write-the-input \
          **What:** `tests/spec-of-record/fixtures/guide.md`; `docs/guide.md § The Ferry` \
          **Why:** The ferry case needs an input. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/guide.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** island-stops \
                    **Holds:** a guide to a harbor \
                    **Snippet:**

                      ~~~~markdown
                      # Invented Harbor

                      See `docs/guide.md § Invented Harbor`.
                      ~~~~
                ````

            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry

                See `docs/guide.md § Invented Harbor`.
                ```

          **Objectives:**
            - **Name:** ferry-case-visible
      `````

  - **Fixture:** design-drafting-fixture-without-a-language \
    **Holds:** a design excerpt drafting a fixture record with an invented heading and reference inside a Snippet fenced without a language \
    **Snippet:**

      `````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide

      ## Design Plan Steps

      **Records:**
        - **Name:** write-the-input \
          **What:** `tests/spec-of-record/fixtures/guide.md` \
          **Why:** The ferry case needs an input. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/guide.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** island-stops \
                    **Holds:** a guide to a harbor \
                    **Snippet:**

                      ~~~~
                      # Invented Harbor

                      See `docs/guide.md § Invented Harbor`.
                      ~~~~
                ````

          **Objectives:**
            - **Name:** ferry-case-visible
      `````

  - **Fixture:** ferry-step-with-goal-source-and-winter-sailings-applying \
    **Holds:** a design approved whose one step names the guide’s ferry section, its Assessed Areas that section and its Winter Sailings subsection with an Impact of applies, its one Assessment for passenger-fares from the second research report \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:df89a36d615b71fd

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

        - **Name:** passenger-fares \
          **Description:** The guide says what a crossing costs a passenger.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

        - **Area:** `docs/guide.md § The Ferry § Winter Sailings` \
          **Impact:**
            - applies

          **Assessments:**
            - **Goal:** passenger-fares \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/2.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-step-with-goal-source-and-winter-sailings-holding-the-sections-goal \
    **Holds:** a design approved whose one step names the guide’s ferry section, its Assessed Areas that section and its Winter Sailings subsection with an Impact of applies, its Assessments for guide-says-when-the-ferry-runs from the first research report and for passenger-fares from the second \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:de8b69b5da166570

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

        - **Name:** passenger-fares \
          **Description:** The guide says what a crossing costs a passenger.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

        - **Area:** `docs/guide.md § The Ferry § Winter Sailings` \
          **Impact:**
            - applies

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

            - **Goal:** passenger-fares \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/2.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-step-with-goal-source-and-winter-sailings-changing \
    **Holds:** a design approved whose one step names the guide’s ferry section, its Assessed Areas that section and its Winter Sailings subsection with an Impact of changes, its one Assessment for passenger-fares from the second research report \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:c0ff5b39e2fedcfa

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

        - **Name:** passenger-fares \
          **Description:** The guide says what a crossing costs a passenger.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

        - **Area:** `docs/guide.md § The Ferry § Winter Sailings` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** passenger-fares \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/2.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-after-a-post-apply-round-and-a-pass \
    **Holds:** the ferry design applying at version 1.0.1, its log holding after its apply entry a self-review, a post-apply review finding one implementation flaw and a second self-review, the pass proving its fix, and no audit \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** self-review-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** post-apply-review-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 1 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** proving the fixes \
          **Settled Judgments:** none

        - **Entry:** self-review-2 \
          **Timestamp:** 2026-01-01T00:00:07Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-drafting-a-table-citing-in-a-cell \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step's Draft holding the guide's section The Ferry with a Decision Table giving no Hit Policy, an outcome cell of its winter row opening with a reference's link \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry

                The ferry leaves from the north quay.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
                **Conditions:** Season

                | Season | The ferry |
                |---|---|
                | "winter" | [`specs/methodology/modeling-constructs.md § Constructs § Decision Table`](/specs/methodology/modeling-constructs.md#decision-table) gives the form of its two winter crossings |
                | not("winter") | runs each hour |
                ```

          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-crossings-collected-with-a-why \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step's Draft holding the guide's section The Ferry with a Collect Decision Table of the crossings by season and day, stating its Why \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry

                The ferry leaves from the north quay.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
                **Order:** any \
                **Hit Policy:** Collect \
                **Conditions:** Season, Day \
                **Input Values:**
                  - Season: "summer", "winter"
                  - Day: "a weekday", "a weekend day"

                **Why:** A day takes every crossing its season runs and every crossing its day runs, so a summer weekend day takes the morning, the evening and the late crossing together, where one row could give it only one.

                | Season | Day | The ferry crosses |
                |---|---|---|
                | - | - | in the morning |
                | "summer" | - | in the evening |
                | - | "a weekend day" | late at night |
                ```

          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-crossings-collected-without-a-why \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step's Draft holding the guide's section The Ferry with a Collect Decision Table of the crossings by season and day, stating no Why \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry

                The ferry leaves from the north quay.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
                **Order:** any \
                **Hit Policy:** Collect \
                **Conditions:** Season, Day \
                **Input Values:**
                  - Season: "summer", "winter"
                  - Day: "a weekday", "a weekend day"

                | Season | Day | The ferry crosses |
                |---|---|---|
                | - | - | in the morning |
                | "summer" | - | in the evening |
                | - | "a weekend day" | late at night |
                ```

          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-the-fares \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its steps naming `docs/fares.md`, its Assessed Areas the sections of `docs/fares.md` its steps change, and two steps: one whose Drafts hold Fare Stamp and Fares whole and add one fact, the Fare Stamp Algorithm's Runs When referring to the section Ferry Crossing of `docs/crossing.md`, the Fares Decision Table with its Name column and a child's fare of 1, and the added fare floor record; and one, depending on the first, whose Draft creates the section Fare Floor beneath Fares, a Constraint that fare is at least fare floor, declaring neither fact \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The fares never say what a child pays." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The fares tell a passenger what a crossing costs, and `docs/fares.md § Fares` gives a child's fare without the least any fare may be.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the fares whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/fares.md § Fare Stamp` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

        - **Area:** `docs/fares.md § Fares` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

        - **Area:** `docs/fares.md § Facts` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** fares-restated \
          **What:** `docs/fares.md § Fare Stamp`; `docs/fares.md § Fares`; `docs/fares.md § Facts` \
          **Why:** The fares never say the quay the stamp is taken at, nor the least a fare may be. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/fares.md § Fare Stamp` \
              **Snippet:**

                ```markdown
                ## Fare Stamp

                The moment a crossing's fares are taken, recorded as the ferry casts off from the north quay.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
                **Inputs:** none \
                **Output:**
                  - sold at

                **Runs When:** `docs/crossing.md § Ferry Crossing`

                | Step | Action |
                |---|---|
                | 1 | Set sold at to now() |
                | 2 | End |
                ```

            - **Place:** `docs/fares.md § Fares` \
              **Snippet:**

                ```markdown
                ## Fares

                What a passenger pays to cross, by their age.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
                **Conditions:** age band \
                **Computed:** fare

                | Name | age band | fare |
                |---|---|---|
                | Adult Fare | "adult" | 4 |
                | Child Fare | "child" | 1 |
                ```

            - **Place:** `docs/fares.md § Facts [Name: fare floor]` \
              **Operation:** add \
              **Snippet:**

                ```markdown
                  - **Name:** fare floor \
                    **Type:** number \
                    **Means:** the least any passenger pays to cross
                ```

          **Objectives:**
            - **Name:** fares-restated-whole \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The fares say where the stamp is taken, what a child pays and the least any fare may be.

        - **Name:** fare-floor-kept \
          **What:** `docs/fares.md § Fares` \
          **Why:** No rule keeps a fare above the least a fare may be. \
          **Depends On Steps:**
            - fares-restated

          **Drafts:**
            - **Place:** `docs/fares.md § Fares § Fare Floor` \
              **Snippet:**

                ```markdown
                ### Fare Floor

                What every fare holds to.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint`

                | Constraint | Applies To | Enforced By |
                |---|---|---|
                | fare >= fare floor | always | nothing: the fares are set by hand, and the harbour master reads them each spring |
                ```

          **Objectives:**
            - **Name:** every-fare-above-the-floor \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** Every fare holds to the least a fare may be.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-the-fare-stamp-run-in-words \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its steps naming `docs/fares.md`, its Assessed Areas the sections of `docs/fares.md` its steps change, and one step whose Draft holds the Fare Stamp Algorithm whole, its Runs When written in words referring to no construct \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The fares never say what a child pays." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The fares tell a passenger what a crossing costs, and `docs/fares.md § Fares` gives a child's fare without the least any fare may be.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the fares whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/fares.md § Fare Stamp` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** fare-stamp-restated \
          **What:** `docs/fares.md § Fare Stamp` \
          **Why:** The stamp never says the quay it is taken at. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/fares.md § Fare Stamp` \
              **Snippet:**

                ```markdown
                ## Fare Stamp

                The moment a crossing's fares are taken, recorded as the ferry casts off from the north quay.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
                **Inputs:** none \
                **Output:**
                  - sold at

                **Runs When:** as the ferry casts off

                | Step | Action |
                |---|---|
                | 1 | Set sold at to now() |
                | 2 | End |
                ```

          **Objectives:**
            - **Name:** fare-stamp-placed \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The stamp says where it is taken.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-the-fare-stamp-into-the-log \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its steps naming `docs/fares.md`, its Assessed Areas the sections of `docs/fares.md` its steps change, and one step whose Draft holds the section Fare Stamp as a sentence alone, declaring no construct \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The fares never say what a child pays." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The fares tell a passenger what a crossing costs, and `docs/fares.md § Fares` gives a child's fare without the least any fare may be.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the fares whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/fares.md § Fare Stamp` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** fare-stamp-logged \
          **What:** `docs/fares.md § Fare Stamp` \
          **Why:** The stamp is kept in the ferry's log, not worked out. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/fares.md § Fare Stamp` \
              **Snippet:**

                ```markdown
                ## Fare Stamp

                The moment a crossing's fares are taken is written in the ferry's log.
                ```

          **Objectives:**
            - **Name:** fare-stamp-in-the-log \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The moment the fares are taken is kept in the ferry's log.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-dropping-the-child-fares-name \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its steps naming `docs/fares.md`, its Assessed Areas the sections of `docs/fares.md` its steps change, and one step whose Draft restates the Fares Decision Table without its Name column, the column a sentence of `docs/crossing.md` cites a row by \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The fares never say what a child pays." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The fares tell a passenger what a crossing costs, and `docs/fares.md § Fares` gives a child's fare without the least any fare may be.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the fares whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/fares.md § Fares` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** fares-by-age \
          **What:** `docs/fares.md § Fares` \
          **Why:** A fare is found by the passenger's age, not by a name. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/fares.md § Fares` \
              **Snippet:**

                ```markdown
                ## Fares

                What a passenger pays to cross, by their age.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
                **Conditions:** age band \
                **Computed:** fare

                | age band | fare |
                |---|---|
                | "adult" | 4 |
                | "child" | 2 |
                ```

          **Objectives:**
            - **Name:** fares-found-by-age \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** Each fare is found by the passenger's age alone.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-two-sections-sharing-a-title \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its first step creating a section Hours beneath The Ferry and another beneath The Lighthouse, and its second rewriting both \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** hours-given \
          **What:** `docs/guide.md` \
          **Why:** Neither the ferry nor the lighthouse gives its hours. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry § Hours` \
              **Snippet:**

                ```markdown
                ### Hours

                The ferry crosses from seven to six.
                ```

            - **Place:** `docs/guide.md § The Lighthouse § Hours` \
              **Snippet:**

                ```markdown
                ### Hours

                The lamp is lit from dusk to dawn.
                ```

          **Objectives:**
            - **Name:** hours-given-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The ferry and the lighthouse each give their hours.

        - **Name:** hours-restated \
          **What:** `docs/guide.md` \
          **Why:** The hours leave out the season. \
          **Depends On Steps:**
            - hours-given

          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry § Hours` \
              **Snippet:**

                ```markdown
                ### Hours

                In summer the ferry crosses from seven to six.
                ```

            - **Place:** `docs/guide.md § The Lighthouse § Hours` \
              **Snippet:**

                ```markdown
                ### Hours

                In summer the lamp is lit from nine to five.
                ```

          **Objectives:**
            - **Name:** hours-restated-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The ferry and the lighthouse each give their summer hours.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-retitling-the-ferry \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step retitling The Ferry The Ferry Crossing \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-retitled \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and not the crossing. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry Crossing

                The ferry leaves from the north quay at seven.
                ```

          **Objectives:**
            - **Name:** ferry-retitled-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the crossing gives its first time.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-retitling-the-ferry-and-drafting-its-subsection \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step retitling The Ferry The Ferry Crossing and then creating a subsection Last Crossing beneath it, by its Place as the files stand \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-retitled \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and not the crossing. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry Crossing

                The ferry leaves from the north quay at seven.
                ```

            - **Place:** `docs/guide.md § The Ferry § Last Crossing` \
              **Snippet:**

                ```markdown
                ### Last Crossing

                The last crossing leaves at six.
                ```

          **Objectives:**
            - **Name:** ferry-retitled-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the crossing gives its first time and its last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-the-ferrys-subsection-and-retitling-it \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step creating a subsection Last Crossing beneath The Ferry, by its Place as the files stand, and then retitling The Ferry The Ferry Crossing \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-retitled \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and not the crossing. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry § Last Crossing` \
              **Snippet:**

                ```markdown
                ### Last Crossing

                The last crossing leaves at six.
                ```

            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry Crossing

                The ferry leaves from the north quay at seven.
                ```

          **Objectives:**
            - **Name:** ferry-retitled-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the crossing gives its first time and its last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-creating-a-section \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step creating a section The Harbour after the guide's last \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** harbour-described \
          **What:** `docs/guide.md` \
          **Why:** The guide never names the harbour. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Harbour` \
              **Snippet:**

                ```markdown
                ## The Harbour

                The harbour shelters the ferry from the westerly gales.
                ```

          **Objectives:**
            - **Name:** harbour-described-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide names the harbour.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-creating-a-file-and-a-section-beneath-a-section-it-creates \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step creating a section Moorings beneath a section The Harbour it also creates, the subsection's Draft first, and a file of the tides under `docs/tides/` \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** harbour-and-tides \
          **What:** `docs/guide.md`; `docs/tides/` \
          **Why:** The guide never names the harbour or the tides. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Harbour § Moorings` \
              **Snippet:**

                ```markdown
                ### Moorings

                A visiting boat moors at the south wall.
                ```

            - **Place:** `docs/guide.md § The Harbour` \
              **Snippet:**

                ```markdown
                ## The Harbour

                The harbour shelters the ferry from the westerly gales.
                ```

            - **Place:** `docs/tides/tables.md` \
              **Snippet:**

                ```markdown
                # Tides

                ## Tide Tables

                High water at the north quay comes twice a day.
                ```

          **Objectives:**
            - **Name:** harbour-and-tides-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide names the harbour and its moorings, and the tides stand in a file of their own.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-a-section-whose-parent-stands-nowhere \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step creating a section Moorings beneath The Harbour, which neither the guide nor a Draft of its step holds \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** moorings-described \
          **What:** `docs/guide.md` \
          **Why:** The guide never says where a boat moors. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Harbour § Moorings` \
              **Snippet:**

                ```markdown
                ### Moorings

                A visiting boat moors at the south wall.
                ```

          **Objectives:**
            - **Name:** moorings-described-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide says where a visiting boat moors.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-outside-its-what \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step's What naming The Ferry and its Draft standing for The Lighthouse \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** lighthouse-restated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The lighthouse never says when its lamp is lit. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Lighthouse` \
              **Snippet:**

                ```markdown
                ## The Lighthouse

                The lamp is lit at dusk.
                ```

          **Objectives:**
            - **Name:** lighthouse-restated-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide says when the lamp is lit.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-a-standing-file-under-its-what \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step's What naming `docs/` as created under and its Draft standing for The Ferry of the guide, a file standing there \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-restated \
          **What:** `docs/` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry

                The ferry leaves from the north quay at seven.
                ```

          **Objectives:**
            - **Name:** ferry-restated-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives its first time.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-a-section-of-a-file-an-earlier-step-creates \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its first step creating a file of the tides under `docs/tides/`, and its second rewriting that file's section Tide Tables \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** tides-given \
          **What:** `docs/tides/` \
          **Why:** The guide gives no tides. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/tides/tables.md` \
              **Snippet:**

                ```markdown
                # Tides

                ## Tide Tables

                High water at the north quay comes twice a day.
                ```

          **Objectives:**
            - **Name:** tides-given-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The tides stand in a file of their own.

        - **Name:** tides-restated \
          **What:** `docs/tides/` \
          **Why:** The tides never say how high the water comes. \
          **Depends On Steps:**
            - tides-given

          **Drafts:**
            - **Place:** `docs/tides/tables.md § Tide Tables` \
              **Snippet:**

                ```markdown
                ## Tide Tables

                High water at the north quay comes twice a day, to the third step.
                ```

          **Objectives:**
            - **Name:** tides-restated-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The tides say how high the water comes.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-a-snippet-holding-a-subsection \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step's Draft standing for The Ferry and holding a subsection Hours beneath it \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-restated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry

                The ferry leaves from the north quay.

                ### Hours

                The ferry crosses from seven to six.
                ```

          **Objectives:**
            - **Name:** ferry-restated-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives its hours.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-redrafting-the-lighthouse \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its first step adding a Basic Table of when the lamp is lit to The Lighthouse, and its second rewriting the section's opening, adding a column to the table, rewording a row's key and moving a sentence after the table \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** lamp-hours-given \
          **What:** `docs/guide.md § The Lighthouse` \
          **Why:** The lighthouse never says when its lamp is lit. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Lighthouse` \
              **Snippet:**

                ```markdown
                ## The Lighthouse

                The lighthouse stands at the western point, and its keeper trims the lamp at dusk.

                **Reference Key:** Season

                | Season | Lit At |
                |---|---|
                | winter | four |
                | summer | nine |
                ```

          **Objectives:**
            - **Name:** lamp-hours-given-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide says when the lamp is lit in each season.

        - **Name:** lamp-hours-restated \
          **What:** `docs/guide.md § The Lighthouse` \
          **Why:** The lamp hours leave out when it is dimmed. \
          **Depends On Steps:**
            - lamp-hours-given

          **Drafts:**
            - **Place:** `docs/guide.md § The Lighthouse` \
              **Snippet:**

                ```markdown
                ## The Lighthouse

                The lighthouse at the western point is kept lit through the dark hours.

                **Reference Key:** Season

                | Season | Lit At | Dimmed At |
                |---|---|---|
                | deep winter | four | eight |
                | summer | nine | five |

                Its keeper trims the lamp at dusk.
                ```

          **Objectives:**
            - **Name:** lamp-hours-restated-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide says when the lamp is lit and dimmed in each season.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-citing-a-heading-a-later-step-creates \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its first step's Draft of The Ferry referring to The Lighthouse § Keeper's Hours, which its second step creates \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-restated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section never says when the keeper can be found. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Ferry` \
              **Snippet:**

                ```markdown
                ## The Ferry

                The ferry leaves from the north quay, as `docs/guide.md § The Lighthouse § Keeper's Hours` gives.
                ```

          **Objectives:**
            - **Name:** ferry-restated-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry says where the keeper's hours stand.

        - **Name:** keepers-hours-given \
          **What:** `docs/guide.md § The Lighthouse` \
          **Why:** The lighthouse never gives its keeper's hours. \
          **Depends On Steps:**
            - ferry-restated

          **Drafts:**
            - **Place:** `docs/guide.md § The Lighthouse § Keeper's Hours` \
              **Snippet:**

                ```markdown
                ### Keeper's Hours

                The keeper is at the lighthouse from noon.
                ```

          **Objectives:**
            - **Name:** keepers-hours-given-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The lighthouse gives its keeper's hours.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-the-facts-leaving-out-a-fact-the-fares-name \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its first step drafting Fares, its Decision Table testing age against majority, and replacing age band with age and adding majority, and its second drafting Fares again, its opening reworded and its table testing against majority still, and removing majority \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The fares never say what a child pays." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The fares tell a passenger what a crossing costs, and `docs/fares.md § Fares` gives a child's fare without the least any fare may be.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the fares whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/fares.md § Fares` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

        - **Area:** `docs/fares.md § Facts` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** fares-by-age \
          **What:** `docs/fares.md § Fares`; `docs/fares.md § Facts` \
          **Why:** A fare is found by an age band, not by the passenger's age. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/fares.md § Fares` \
              **Snippet:**

                ```markdown
                ## Fares

                What a passenger pays to cross, by their age.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
                **Conditions:** age \
                **Computed:** fare

                | Name | age | fare |
                |---|---|---|
                | Adult Fare | >= majority | 4 |
                | Child Fare | < majority | 2 |
                ```

            - **Place:** `docs/fares.md § Facts [Name: age band]` \
              **Operation:** remove

            - **Place:** `docs/fares.md § Facts [Name: age]` \
              **Operation:** add \
              **Snippet:**

                ```markdown
                  - **Name:** age \
                    **Type:** number \
                    **Means:** the passenger's age in years
                ```

            - **Place:** `docs/fares.md § Facts [Name: majority]` \
              **Operation:** add \
              **Snippet:**

                ```markdown
                  - **Name:** majority \
                    **Type:** number \
                    **Means:** the age from which a passenger pays the adult fare
                ```

          **Objectives:**
            - **Name:** fares-by-age-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** Each fare is found by the passenger's age.

        - **Name:** facts-trimmed \
          **What:** `docs/fares.md § Fares`; `docs/fares.md § Facts` \
          **Why:** The fares never say the age is counted in years. \
          **Depends On Steps:**
            - fares-by-age

          **Drafts:**
            - **Place:** `docs/fares.md § Fares` \
              **Snippet:**

                ```markdown
                ## Fares

                What a passenger pays to cross, by their age in years.

                **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
                **Conditions:** age \
                **Computed:** fare

                | Name | age | fare |
                |---|---|---|
                | Adult Fare | >= majority | 4 |
                | Child Fare | < majority | 2 |
                ```

            - **Place:** `docs/fares.md § Facts [Name: majority]` \
              **Operation:** remove

          **Objectives:**
            - **Name:** facts-trimmed-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The fares say the age is counted in years.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-citing-a-fare-the-fares-do-not-name \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step drafting Children of the crossing, citing Infant Fare in the fares table, a row the fares do not name \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The fares never say what a child pays." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The fares tell a passenger what a crossing costs, and `docs/fares.md § Fares` gives a child's fare without the least any fare may be.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the fares whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/fares.md § Fares` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** infants-fared \
          **What:** `docs/crossing.md § Children` \
          **Why:** The crossing never says what an infant pays. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/crossing.md § Children` \
              **Snippet:**

                ```markdown
                ## Children

                An infant crosses at the fare `docs/fares.md § Fares [Name: Infant Fare]` gives.
                ```

          **Objectives:**
            - **Name:** infants-fared-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The crossing says what an infant pays.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** code-design-drafting-its-means \
    **Holds:** the design code-design in progress at version 1.0.1, its Scope code and its one step carrying a Draft of `src/ferry.py` holding only the function it writes, annotated as citing the guide’s ferry section \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** code-design \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** code \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `src/ferry.py` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/implement-specs/code-design/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `src/ferry.py` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `src/ferry.py` \
              **Snippet:**

                ```python
                # @app-spec: docs/guide.md § The Ferry
                def first_crossing():
                    return "07:00"
                ```

          **Objectives:**
            - **Name:** ferry-times-stated-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The code gives the time of the first crossing.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** code-design-with-researched-ferry-draft \
    **Holds:** the design code-design approved at version 1.0.1, its Scope code, its one step carrying a Draft of `src/ferry.py` annotated as citing the guide’s ferry section, and a log holding a handed-off judgment and a plan-approval \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** code-design \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** code \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `src/ferry.py` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/implement-specs/code-design/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `src/ferry.py` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `src/ferry.py` \
              **Snippet:**

                ```python
                # @app-spec: docs/guide.md § The Ferry
                def first_crossing():
                    return "07:00"
                ```

          **Objectives:**
            - **Name:** ferry-times-stated-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The code gives the time of the first crossing.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** code-design-drafting-an-annotation-citing-no-section \
    **Holds:** the design code-design in progress at version 1.0.1, its Scope code and its one step carrying a Draft of `src/ferry.py` whose annotation cites the missing harbour section \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** code-design \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** code \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `src/ferry.py` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/implement-specs/code-design/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `src/ferry.py` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `src/ferry.py` \
              **Snippet:**

                ```python
                # @app-spec: docs/guide.md § The Harbour
                def first_crossing():
                    return "07:00"
                ```

          **Objectives:**
            - **Name:** ferry-times-stated-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The code gives the time of the first crossing.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** two-piers \
    **Holds:** a fixture file of two fixtures, old-pier and new-pier, the Snippet of each referring to old-pier \
    **Snippet:**

      ``````markdown
      ## Test Fixtures

      **Records:**
        - **Fixture:** old-pier \
          **Holds:** old schedule \
          **Snippet:**

            ```markdown
            See `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: old-pier]`.
            ```

        - **Fixture:** new-pier \
          **Holds:** new schedule \
          **Snippet:**

            ```markdown
            See `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: old-pier]`.
            ```
      ``````

  - **Fixture:** crossing-uses-old-pier \
    **Holds:** a fixture file of one fixture, crossing, its Holds and its Snippet each referring to the fixture old-pier of `piers.md` \
    **Snippet:**

      ``````markdown
      ## Test Fixtures

      **Records:**
        - **Fixture:** crossing \
          **Holds:** a connection to `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: old-pier]` \
          **Snippet:**

            ```markdown
            See `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: old-pier]`.
            ```
      ``````

  - **Fixture:** pier-wrong-title \
    **Holds:** a step whose Draft creates the fixture file `added.md`, opening with the title Piers in place of the Test Fixtures heading, its one record referring to the fixture old-pier \
    **Snippet:**

      ``````markdown
      ## Design Plan Steps

      **Records:**
        - **Name:** update-piers \
          **What:** `tests/spec-of-record/fixtures/added.md` \
          **Why:** The old pier is closed. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/added.md` \
              **Snippet:**

                ````markdown
                # Piers

                **Records:**
                  - **Fixture:** pier \
                    **Holds:** a pier \
                    **Snippet:**

                      ```markdown
                      See `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: old-pier]`.
                      ```
                ````
      ``````

  - **Fixture:** pier-repeated-title \
    **Holds:** a step whose Draft replaces the fixture file `piers.md` with one holding the Test Fixtures heading twice, its one record referring to the fixture old-pier \
    **Snippet:**

      ``````markdown
      ## Design Plan Steps

      **Records:**
        - **Name:** update-piers \
          **What:** `tests/spec-of-record/fixtures/piers.md` \
          **Why:** The old pier is closed. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/piers.md` \
              **Operation:** replace \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                ## Test Fixtures

                **Records:**
                  - **Fixture:** pier \
                    **Holds:** a pier \
                    **Snippet:**

                      ```markdown
                      See `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: old-pier]`.
                      ```
                ````
      ``````

  - **Fixture:** pier-missing-target \
    **Holds:** a step whose Draft creates the fixture file `added.md`, its one record referring to the fixture `absent` in its Holds and old-pier in its Snippet \
    **Snippet:**

      ``````markdown
      ## Design Plan Steps

      **Records:**
        - **Name:** update-piers \
          **What:** `tests/spec-of-record/fixtures/added.md` \
          **Why:** The old pier is closed. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/added.md` \
              **Snippet:**

                ````markdown
                ## Test Fixtures

                **Records:**
                  - **Fixture:** pier \
                    **Holds:** a connection to `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: absent]` \
                    **Snippet:**

                      ```markdown
                      See `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: old-pier]`.
                      ```
                ````
      ``````

  - **Fixture:** pier-removed \
    **Holds:** a step whose one Draft removes the fixture old-pier from `piers.md` \
    **Snippet:**

      ``````markdown
      ## Design Plan Steps

      **Records:**
        - **Name:** update-piers \
          **What:** `tests/spec-of-record/fixtures/piers.md` \
          **Why:** The old pier is closed. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: old-pier]` \
              **Operation:** remove
      ``````

  - **Fixture:** pier-retargeted \
    **Holds:** a step whose Drafts remove the fixture old-pier from `piers.md` and replace the fixture crossing of `crossings.md`, its Holds referring to new-pier and its Snippet old-pier \
    **Snippet:**

      ``````markdown
      ## Design Plan Steps

      **Records:**
        - **Name:** update-piers \
          **What:** `tests/spec-of-record/fixtures/piers.md`; `tests/spec-of-record/fixtures/crossings.md` \
          **Why:** The old pier is closed. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: old-pier]` \
              **Operation:** remove

            - **Place:** `tests/spec-of-record/fixtures/crossings.md § Test Fixtures [Fixture: crossing]` \
              **Operation:** replace \
              **Snippet:**

                ````markdown
                  - **Fixture:** crossing \
                    **Holds:** a connection to `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: new-pier]` \
                    **Snippet:**

                      ```markdown
                      See `tests/spec-of-record/fixtures/piers.md § Test Fixtures [Fixture: old-pier]`.
                      ```
                ````
      ``````

  - **Fixture:** ferry-design-applying-its-targeted-and-exhaustive-audit-runs \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, a log of five entries ending in apply, then a targeted run's audit-specs entry and an earlier exhaustive audit's beside it settling documentation \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** audit-specs-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating \
          **Audit Kind:** targeted

        - **Entry:** audit-specs-2 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating \
          **Audit Kind:** full \
          **Settled Sub-scopes:** documentation

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-its-two-targeted-audit-runs \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, a log of five entries ending in apply, then two targeted runs' audit-specs entries \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** audit-specs-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating \
          **Audit Kind:** targeted

        - **Entry:** audit-specs-2 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating \
          **Audit Kind:** targeted

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-its-exhaustive-audit-run \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, a log of five entries ending in apply, then an earlier exhaustive audit's audit-specs entry settling documentation \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** audit-specs-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating \
          **Audit Kind:** full \
          **Settled Sub-scopes:** documentation

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** draft-decision-roles \
    **Holds:** a section Fields whose table of roles spells Field.Required and Record.Unique each `true` and `false` \
    **Snippet:**

      ```markdown
      ## Fields

      **Reference Key:** Role \
      **Required:** True, False

      | Role | True | False |
      |---|---|---|
      | Field.Required | true | false |
      | Record.Unique | true | false |
      ```

  - **Fixture:** draft-inherited-obligations \
    **Holds:** an abstract Record Form Vessel whose Identifier is unique and required, a Record Form Ferry extending it with a Berth required where moored, and a list of two ferries of different identifiers \
    **Snippet:**

      ```markdown
      ## Vessel

      Each vessel has a register identifier.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Vessels \
      **Modifier:** Abstract \
      **Reference Key:** Identifier

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Identifier | true | true | | text | the vessel identifier |

      ## Ferry

      A moored ferry has an assigned berth.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Extends:** `§ Vessel` \
      **Plural Name:** Ferries

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Berth | false | where moored | | text | the mooring |

      ## Ferries

      **Records:**
        - **Identifier:** Sloop

        - **Identifier:** Swift
      ```

  - **Fixture:** draft-displaced-requirement \
    **Holds:** a Record Form Pier whose field Depth gives its Required as `yes`, its Default Value cell empty \
    **Snippet:**

      ```markdown
      ## Pier

      A pier stands in water of a measured depth.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Piers \
      **Reference Key:** Name

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Name | true | true | | text | the pier |
      | Depth | false | yes | | text | the measured depth |
      ```

  - **Fixture:** draft-local-headings \
    **Holds:** a section Quay referring to itself, holding two register examples: the first a Route referring to a row of its own table of quays and a section of the modeling constructs, the second a Route referring to a Quay the example does not hold \
    **Snippet:**

      ````markdown
      ## Quay

      See `§ Quay`.

      ### Example of a ferry register

      #### Example Introductions

      **Records:**
        - **Name:** ferry-register \
          **Purpose:** Example to follow \
          **Expected Behavior:** A route identifies its quay.

      #### Worked Example

      ```markdown
      ## Route

      See `§ Quay [Name: West]` and `specs/methodology/modeling-constructs.md § Fields`.

      ## Quay

      **Reference Key:** Name

      | Name | Depth |
      |---|---|
      | West | 12 |
      ```

      ### Example of an incomplete register

      #### Example Introductions

      **Records:**
        - **Name:** missing-quay \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** A route identifies its quay. \
          **Warning Sign:** The register has no quay. \
          **Consequence:** The skipper cannot find the berth.

      #### Worked Example

      ```markdown
      ## Route

      See `§ Quay`.
      ```
      ````

  - **Fixture:** ferry-research-after-two-applies \
    **Holds:** a log with a research report from the first apply, a second apply and its review, and both returns to drafting \
    **Snippet:**

      ```markdown
      # Design Document

      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1

        - **Entry:** handed-off-judgment-1

        - **Entry:** entered-1 \
          **Reason:** sent back

        - **Entry:** plan-approval-1

        - **Entry:** apply-2

        - **Entry:** post-apply-review-1

        - **Entry:** entered-2 \
          **Reason:** sent back
      ```

  - **Fixture:** ferry-plan-before-reading \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its log holding history-started, entered, goals-agreed, frame-agreed and plan-change, and no entry of a reading \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** child-of-ferry \
    **Holds:** the header of a design named child, its Spawned By ferry-times-in-the-guide \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** child \
      **Spawned By:** ferry-times-in-the-guide
      ```

  - **Fixture:** handoff-target-empty \
    **Holds:** a design named child, its Spawned By none, its Purpose the words `Awaiting work.` \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** child \
      **Spawned By:** none

      ## Purpose

      Awaiting work.
      ```

  - **Fixture:** handoff-target-first \
    **Holds:** a design named child, its Spawned By none, its Purpose the line `work-1` \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** child \
      **Spawned By:** none

      ## Purpose

      work-1
      ```

  - **Fixture:** handoff-target-both \
    **Holds:** a design named child, its Spawned By none, its Purpose the lines `work-1` and `work-2` \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** child \
      **Spawned By:** none

      ## Purpose

      work-1
      work-2
      ```

  - **Fixture:** draft-prior-roles \
    **Holds:** a section Record Form beneath Constructs, and a section Fields whose table of roles spells Field.Required `yes` and `no` and Record.Unique `true` and `false` \
    **Snippet:**

      ```markdown
      ## Constructs

      ### Record Form

      ## Fields

      **Reference Key:** Role \
      **Required:** True, False

      | Role | True | False |
      |---|---|---|
      | Field.Required | yes | no |
      | Record.Unique | true | false |
      ```

  - **Fixture:** draft-presence-row \
    **Holds:** one table row, the role Field.Required spelled `true` and `false` \
    **Snippet:**

      ```markdown
      | Field.Required | true | false |
      ```

  - **Fixture:** draft-whole-roles \
    **Holds:** a section Fields opening with a sentence, its table of roles spelling Field.Required and Record.Unique each `true` and `false` \
    **Snippet:**

      ```markdown
      ## Fields

      Presence and uniqueness use the same answers.

      **Reference Key:** Role \
      **Required:** True, False

      | Role | True | False |
      |---|---|---|
      | Field.Required | true | false |
      | Record.Unique | true | false |
      ```

  - **Fixture:** draft-earlier-register \
    **Holds:** a Record Form Vessel whose Identifier gives its Unique as `true` and its Required as `yes` \
    **Snippet:**

      ```markdown
      ## Vessel

      Each vessel has a register identifier.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Vessels \
      **Reference Key:** Identifier

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Identifier | true | yes | | text | the vessel identifier |
      ```

  - **Fixture:** draft-boolean-defaults \
    **Holds:** a Record Form Ferry whose section field Published defaults to `false`, whose record field Open defaults to `true` and whose Berth is required after the ferry docks, and a list whose Published is `true` and whose one ferry's Open is `false` \
    **Snippet:**

      ```markdown
      ## Ferry

      A crossing open for bookings.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Ferries \
      **Reference Key:** Identifier

      **Table Name:** Section Fields

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Published | false | false | "true", "false" | whether passengers can see the list |

      **Table Name:** Record Fields

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Identifier | true | true | | text | the vessel identifier |
      | Open | false | false | true | "true", "false" | whether the vessel takes bookings |
      | Berth | false | after the ferry docks | | text | where to board |

      ## Ferries

      **Published:** true \
      **Records:**
        - **Identifier:** crossing \
          **Open:** false
      ```

  - **Fixture:** draft-invalid-defaults \
    **Holds:** a Record Form Ferry whose section field Published gives its Default Value as `yes` and whose record field Open gives its as `"true"` in quotes \
    **Snippet:**

      ```markdown
      ## Ferry

      A crossing open for bookings.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Ferries \
      **Reference Key:** Identifier

      **Table Name:** Section Fields

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Published | false | yes | "true", "false" | whether passengers can see the list |

      **Table Name:** Record Fields

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Identifier | true | true | | text | the vessel identifier |
      | Open | false | false | "true" | "true", "false" | whether the vessel takes bookings |
      ```

  - **Fixture:** draft-invalid-presence \
    **Holds:** a Record Form Ferry of an Identifier and a Berth, the Required of its Berth `treu` \
    **Snippet:**

      ```markdown
      ## Ferry

      A moored ferry has an assigned berth.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Ferries \
      **Reference Key:** Identifier

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Identifier | true | true | | text | the vessel identifier |
      | Berth | false | treu | | text | the mooring |
      ```

  - **Fixture:** draft-old-presence \
    **Holds:** a Record Form Ferry of an Identifier and a Berth, the Required of its Berth `yes` \
    **Snippet:**

      ```markdown
      ## Ferry

      A moored ferry has an assigned berth.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Ferries \
      **Reference Key:** Identifier

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Identifier | true | true | | text | the vessel identifier |
      | Berth | false | yes | | text | the mooring |
      ```

  - **Fixture:** draft-duplicate-ferry \
    **Holds:** an abstract Record Form Vessel, a Record Form Ferry inheriting its unique Identifier, and a list of two ferries whose Identifier is Sloop \
    **Snippet:**

      ```markdown
      ## Vessel

      Each vessel has a register identifier.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Vessels \
      **Modifier:** Abstract \
      **Reference Key:** Identifier

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Identifier | true | true | | text | the vessel identifier |

      ## Ferry

      A moored ferry has an assigned berth.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Extends:** `§ Vessel` \
      **Plural Name:** Ferries

      ## Ferries

      **Records:**
        - **Identifier:** Sloop

        - **Identifier:** Sloop
      ```

  - **Fixture:** draft-missing-identifier \
    **Holds:** an abstract Record Form Vessel, a Record Form Ferry inheriting its required Identifier, and a list of two ferries, the second holding a Berth and no Identifier \
    **Snippet:**

      ```markdown
      ## Vessel

      Each vessel has a register identifier.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Vessels \
      **Modifier:** Abstract \
      **Reference Key:** Identifier

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Identifier | true | true | | text | the vessel identifier |

      ## Ferry

      A moored ferry has an assigned berth.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Extends:** `§ Vessel` \
      **Plural Name:** Ferries

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Berth | false | where moored | | text | the mooring |

      ## Ferries

      **Records:**
        - **Identifier:** Sloop

        - **Berth:** West
      ```

  - **Fixture:** draft-bare-domain \
    **Holds:** a Record Form Ferry of an Identifier and a Berth, the Values of its Berth `true, false` without quotes \
    **Snippet:**

      ```markdown
      ## Ferry

      A moored ferry has an assigned berth.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Ferries \
      **Reference Key:** Identifier

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Identifier | true | true | | text | the vessel identifier |
      | Berth | false | where moored | | true, false | the mooring |
      ```

  - **Fixture:** draft-unknown-role \
    **Holds:** a section Fields whose table of roles has one row, a role named Other \
    **Snippet:**

      ```markdown
      ## Fields

      **Reference Key:** Role \
      **Required:** True, False

      | Role | True | False |
      |---|---|---|
      | Other | true | false |
      ```

  - **Fixture:** draft-duplicate-role \
    **Holds:** a section Fields whose table of roles has two rows for Record.Unique \
    **Snippet:**

      ```markdown
      ## Fields

      **Reference Key:** Role \
      **Required:** True, False

      | Role | True | False |
      |---|---|---|
      | Record.Unique | true | false |
      | Record.Unique | true | false |
      ```

  - **Fixture:** draft-extra-cell \
    **Holds:** a section Fields whose table of three columns has a row of four cells, for the role Field.Required \
    **Snippet:**

      ```markdown
      ## Fields

      **Reference Key:** Role \
      **Required:** True, False

      | Role | True | False |
      |---|---|---|
      | Field.Required | true | false | extra |
      ```

  - **Fixture:** draft-missing-required-list \
    **Holds:** a section Fields whose table of roles has a Reference Key and no Required field \
    **Snippet:**

      ```markdown
      ## Fields

      **Reference Key:** Role

      | Role | True | False |
      |---|---|---|
      | Field.Required | true | false |
      ```

  - **Fixture:** draft-unbound-protocol \
    **Holds:** a State Machine's table of fields whose Protocol takes `"enabled"` or `"disabled"` and defaults to `disabled`, and no table of roles \
    **Snippet:**

      ```markdown
      ## Constructs

      ### State Machine

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Protocol | false | disabled | "enabled", "disabled" | whether the machine is a protocol |
      ```

  - **Fixture:** protocol-revised-section \
    **Holds:** a section Fields, its table of roles spelling State Machine.Protocol `enabled` and `disabled` \
    **Snippet:**

      ```markdown
      ## Fields

      **Reference Key:** Role \
      **Required:** True, False

      | Role | True | False |
      |---|---|---|
      | State Machine.Protocol | enabled | disabled |
      ```

  - **Fixture:** protocol-revised-row \
    **Holds:** one table row, the role State Machine.Protocol spelled `enabled` and `disabled` \
    **Snippet:**

      ```markdown
      | State Machine.Protocol | enabled | disabled |
      ```

  - **Fixture:** draft-bound-protocol \
    **Holds:** a table of roles spelling State Machine.Protocol `true` and `false`, and a State Machine's table of fields whose Protocol takes the same two values in quotes \
    **Snippet:**

      ```markdown
      ## Fields

      **Reference Key:** Role \
      **Required:** True, False

      | Role | True | False |
      |---|---|---|
      | State Machine.Protocol | true | false |

      ## Constructs

      ### State Machine

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Protocol | false | false | "true", "false" | whether the machine is a protocol |
      ```

  - **Fixture:** draft-unquoted-protocol \
    **Holds:** a table of roles spelling State Machine.Protocol `true` and `false`, and a State Machine's table of fields whose Protocol gives its Values as `true, false` without quotes \
    **Snippet:**

      ```markdown
      ## Fields

      **Reference Key:** Role \
      **Required:** True, False

      | Role | True | False |
      |---|---|---|
      | State Machine.Protocol | true | false |

      ## Constructs

      ### State Machine

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Protocol | false | false | true, false | whether the machine is a protocol |
      ```

  - **Fixture:** draft-unknown-quay \
    **Holds:** a section Quay holding two register examples, the first a Route referring to the quay East of its own section Quay beside a table of quays whose one row is West, the second a Route referring to a Quay the example does not hold \
    **Snippet:**

      ````markdown
      ## Quay

      See `§ Quay`.

      ### Example of a ferry register

      #### Example Introductions

      **Records:**
        - **Name:** ferry-register \
          **Purpose:** Example to follow \
          **Expected Behavior:** A route identifies its quay.

      #### Worked Example

      ```markdown
      ## Route

      See `§ Quay [Name: East]` and `specs/methodology/modeling-constructs.md § Fields`.

      ## Quay

      **Reference Key:** Name

      | Name | Depth |
      |---|---|
      | West | 12 |
      ```

      ### Example of an incomplete register

      #### Example Introductions

      **Records:**
        - **Name:** missing-quay \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** A route identifies its quay. \
          **Warning Sign:** The register has no quay. \
          **Consequence:** The skipper cannot find the berth.

      #### Worked Example

      ```markdown
      ## Route

      See `§ Quay`.
      ```
      ````

  - **Fixture:** draft-external-route \
    **Holds:** a section Quay holding two register examples, the first a Route referring to the section Route of `specs/methodology/modeling-constructs.md`, the second a Route referring to a Quay the example does not hold \
    **Snippet:**

      ````markdown
      ## Quay

      See `§ Quay`.

      ### Example of a ferry register

      #### Example Introductions

      **Records:**
        - **Name:** ferry-register \
          **Purpose:** Example to follow \
          **Expected Behavior:** A route identifies its quay.

      #### Worked Example

      ```markdown
      ## Route

      See `§ Quay [Name: West]` and `specs/methodology/modeling-constructs.md § Route`.

      ## Quay

      **Reference Key:** Name

      | Name | Depth |
      |---|---|
      | West | 12 |
      ```

      ### Example of an incomplete register

      #### Example Introductions

      **Records:**
        - **Name:** missing-quay \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** A route identifies its quay. \
          **Warning Sign:** The register has no quay. \
          **Consequence:** The skipper cannot find the berth.

      #### Worked Example

      ```markdown
      ## Route

      See `§ Quay`.
      ```
      ````

  - **Fixture:** draft-outside-route \
    **Holds:** a section Quay referring to a section Route of its own file, a heading only its two register examples hold, the second a Route referring to a Quay the example does not hold \
    **Snippet:**

      ````markdown
      ## Quay

      See `§ Route`.

      ### Example of a ferry register

      #### Example Introductions

      **Records:**
        - **Name:** ferry-register \
          **Purpose:** Example to follow \
          **Expected Behavior:** A route identifies its quay.

      #### Worked Example

      ```markdown
      ## Route

      See `§ Quay [Name: West]` and `specs/methodology/modeling-constructs.md § Fields`.

      ## Quay

      **Reference Key:** Name

      | Name | Depth |
      |---|---|
      | West | 12 |
      ```

      ### Example of an incomplete register

      #### Example Introductions

      **Records:**
        - **Name:** missing-quay \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** A route identifies its quay. \
          **Warning Sign:** The register has no quay. \
          **Consequence:** The skipper cannot find the berth.

      #### Worked Example

      ```markdown
      ## Route

      See `§ Quay`.
      ```
      ````

  - **Fixture:** draft-renamed-ledger \
    **Holds:** a section Quay holding two register examples, the block of each standing under the title Ferry ledger, the second a Route referring to a Quay the example does not hold \
    **Snippet:**

      ````markdown
      ## Quay

      See `§ Quay`.

      ### Example of a ferry register

      #### Example Introductions

      **Records:**
        - **Name:** ferry-register \
          **Purpose:** Example to follow \
          **Expected Behavior:** A route identifies its quay.

      #### Ferry ledger

      ```markdown
      ## Route

      See `§ Quay [Name: West]` and `specs/methodology/modeling-constructs.md § Fields`.

      ## Quay

      **Reference Key:** Name

      | Name | Depth |
      |---|---|
      | West | 12 |
      ```

      ### Example of an incomplete register

      #### Example Introductions

      **Records:**
        - **Name:** missing-quay \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** A route identifies its quay. \
          **Warning Sign:** The register has no quay. \
          **Consequence:** The skipper cannot find the berth.

      #### Ferry ledger

      ```markdown
      ## Route

      See `§ Quay`.
      ```
      ````

  - **Fixture:** draft-empty-ledger \
    **Holds:** a section Quay holding two register examples, neither block holding a heading above its reference to a quay, the second referring to a Quay its block does not hold \
    **Snippet:**

      ````markdown
      ## Quay

      See `§ Quay`.

      ### Example of a ferry register

      #### Example Introductions

      **Records:**
        - **Name:** ferry-register \
          **Purpose:** Example to follow \
          **Expected Behavior:** A route identifies its quay.

      #### Worked Example

      ```markdown


      See `§ Quay [Name: West]` and `specs/methodology/modeling-constructs.md § Fields`.

      ## Quay

      **Reference Key:** Name

      | Name | Depth |
      |---|---|
      | West | 12 |
      ```

      ### Example of an incomplete register

      #### Example Introductions

      **Records:**
        - **Name:** missing-quay \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** A route identifies its quay. \
          **Warning Sign:** The register has no quay. \
          **Consequence:** The skipper cannot find the berth.

      #### Worked Example

      ```markdown


      See `§ Quay`.
      ```
      ````

  - **Fixture:** ferry-step-with-goal-source-and-winter-sailings-clarification \
    **Holds:** a design approved whose one step names the guide’s ferry section, its Assessed Areas that section and its Winter Sailings subsection with an Impact of applies, its one Assessment for passenger-fares from the second research report and the visitor explained as the same ferry traveler after the original account \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:c784fdfcd7ab81cd

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      **Clarifications:** A visitor means a traveler using this ferry. The crossing decision and the times the traveler needs are unchanged.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

        - **Name:** passenger-fares \
          **Description:** The guide says what a crossing costs a passenger.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

        - **Area:** `docs/guide.md § The Ferry § Winter Sailings` \
          **Impact:**
            - applies

          **Assessments:**
            - **Goal:** passenger-fares \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/2.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-step-with-goal-source-and-winter-sailings-new-beneficiary \
    **Holds:** a design approved whose one step names the guide’s ferry section, its Assessed Areas that section and its Winter Sailings subsection with an Impact of applies, its one Assessment for passenger-fares from the second research report and a freight dispatcher in the account in place of the visitor \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:bbb1b606e85f5449

      ## Purpose

      The guide tells a freight dispatcher how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

        - **Name:** passenger-fares \
          **Description:** The guide says what a crossing costs a passenger.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

        - **Area:** `docs/guide.md § The Ferry § Winter Sailings` \
          **Impact:**
            - applies

          **Assessments:**
            - **Goal:** passenger-fares \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/2.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-step-with-goal-source-and-winter-sailings-unsupported-clarification \
    **Holds:** a design approved whose one step names the guide’s ferry section, its Assessed Areas that section and its Winter Sailings subsection with an Impact of applies, its one Assessment for passenger-fares from the second research report and a different beneficiary in the account followed by an explanation referring to the earlier visitor \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:4ec621d2738c24c2

      ## Purpose

      The guide tells a freight dispatcher how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      **Clarifications:** A visitor means a traveler using this ferry. The crossing decision and the times the traveler needs are unchanged.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

        - **Name:** passenger-fares \
          **Description:** The guide says what a crossing costs a passenger.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessments:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

        - **Area:** `docs/guide.md § The Ferry § Winter Sailings` \
          **Impact:**
            - applies

          **Assessments:**
            - **Goal:** passenger-fares \
              **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/2.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-required-index-canon \
    **Holds:** a ferry design applying in canon-specs with an additional index recorded against apply-1 and Objective section-gives-the-first-and-last-crossing \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** canon-specs \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** required-work-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Places:** specs/index.md \
          **Activity:** {"subject":"apply-1","value":["section-gives-the-first-and-last-crossing","publish the changed directory"]}

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-required-index-application \
    **Holds:** a ferry design applying in application-specs with an additional index recorded against apply-1 and Objective section-gives-the-first-and-last-crossing \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** application-specs \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** required-work-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Places:** specs/index.md \
          **Activity:** {"subject":"apply-1","value":["section-gives-the-first-and-last-crossing","publish the changed directory"]}

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-required-index-other-apply \
    **Holds:** a ferry design applying in canon-specs with an additional index recorded against apply-2 and Objective section-gives-the-first-and-last-crossing \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** canon-specs \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** required-work-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Places:** specs/index.md \
          **Activity:** {"subject":"apply-2","value":["section-gives-the-first-and-last-crossing","publish the changed directory"]}

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-required-index-unknown-objective \
    **Holds:** a ferry design applying in canon-specs with an additional index recorded against apply-1 and Objective unrelated \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** canon-specs \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** required-work-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Places:** specs/index.md \
          **Activity:** {"subject":"apply-1","value":["unrelated","publish the changed directory"]}

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-drafting-index \
    **Holds:** a ferry design drafting a section of specs/index.md before application \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** hours-given \
          **What:** `specs/index.md` \
          **Why:** The ferry hours are missing. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `specs/index.md § The Ferry § Hours` \
              **Snippet:**

                ```markdown
                ### Hours

                The ferry crosses from seven to six.
                ```

          **Objectives:**
            - **Name:** hours-given-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The ferry gives its hours.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-drafting-architecture \
    **Holds:** a ferry design drafting a section of specs/architecture.md before application \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** hours-given \
          **What:** `specs/architecture.md` \
          **Why:** The ferry hours are missing. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `specs/architecture.md § The Ferry § Hours` \
              **Snippet:**

                ```markdown
                ### Hours

                The ferry crosses from seven to six.
                ```

          **Objectives:**
            - **Name:** hours-given-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The ferry gives its hours.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-naming-the-harbour \
    **Holds:** a step naming The Harbour in What and drafting Moorings beneath it, leaving the parent heading to application \
    **Snippet:**

      ````markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** moorings-described \
          **What:** `docs/guide.md § The Harbour` \
          **Why:** The guide never says where a boat moors. \
          **Depends On Steps:** none \
          **Drafts:**
            - **Place:** `docs/guide.md § The Harbour § Moorings` \
              **Snippet:**

                ```markdown
                ### Moorings

                A visiting boat moors at the south wall.
                ```

          **Objectives:**
            - **Name:** moorings-described-done \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The guide says where a visiting boat moors.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ````

  - **Fixture:** ferry-design-independent-outside-scope \
    **Holds:** an application design with matching independent permission and edit for a file belonging to the canon \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** application-specs \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** change-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Activity:** {"subject":"apply-1","value":"specs/methodology/index.md"}

        - **Entry:** direct-edit-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Design Version:** 1.0.1 \
          **Places:** specs/methodology/index.md \
          **Activity:** {"subject":"change-authorized-1"}

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** changed-proposal-exclusion \
    **Holds:** the changed Out of Scope text for a proposal whose review read the earlier wording \
    **Snippet:**

      ```markdown
      Nothing the research found is left aside.
      ```
