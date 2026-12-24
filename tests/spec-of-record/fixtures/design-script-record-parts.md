## Test Fixtures

**Records:**
  - **Fixture:** reliances-on-one-design \
    **Holds:** a Reliances field holding one Reliance, on the design quay-rebuilt at version 1.0.0 \
    **Snippet:**

      ```markdown
      **Reliances:**
        - **Design:** quay-rebuilt \
          **Version:** 1.0.0 \
          **Relies On:** The quay stands where the ferry leaves.
      ```

  - **Fixture:** triages-under-a-table-of-ferries \
    **Holds:** a section Kept Observation holding a section Triages of a table of ferries, then a table keyed by its last column, Triage, of the triages folded in and open, an escaped pipe in the cell before folded in \
    **Snippet:**

      ```markdown
      ## Kept Observation

      ### Triages

      | Ferry | Berth |
      |---|---|
      | Heron | north |

      **Reference Key:** Triage

      | Meaning | Triage |
      |---|---|
      | taken \| joined | folded in |
      | undecided | open |
      ```

  - **Fixture:** scopes-and-impacts-written-last \
    **Holds:** a section Ferry Scopes holding a table of the scopes `north` and `south` and a table of the impacts `moves` and `none`, each keyed by its last column, Scope and Impact, an escaped pipe in the cell before `north` \
    **Snippet:**

      ```markdown
      ## Ferry Scopes

      **Reference Key:** Scope

      | Bounds | Scope |
      |---|---|
      | the north \| east berths | `north` |
      | the south berths | `south` |

      **Reference Key:** Impact

      | Means | Impact |
      |---|---|
      | a berth moves | `moves` |
      | no berth moves | `none` |
      ```
