## Test Fixtures

**Records:**
  - **Fixture:** shoal-direct \
    **Holds:** a reference directly under Shoal \
    **Snippet:**

      ```markdown
      ## Shoal

      ### Check Reference

      `specs/methodology/rule-checks/shoal.md § Shoal`
      ```

  - **Fixture:** shoal-late \
    **Holds:** a reference following another heading at the same level \
    **Snippet:**

      ```markdown
      ## Shoal

      ### Another rule

      A different duty.

      ### Check Reference

      `specs/methodology/rule-checks/shoal.md § Shoal`
      ```

  - **Fixture:** shoal-absent \
    **Holds:** the Shoal heading alone \
    **Snippet:**

      ```markdown
      ## Shoal
      ```

  - **Fixture:** shoal-repeated \
    **Holds:** two direct references to the same group \
    **Snippet:**

      ```markdown
      ## Shoal

      ### Check Reference

      `specs/methodology/rule-checks/shoal.md § Shoal`

      ### Check Reference

      `specs/methodology/rule-checks/shoal.md § Shoal`
      ```

  - **Fixture:** shoal-shared \
    **Holds:** two rules claiming the same group \
    **Snippet:**

      ```markdown
      ## Shoal

      ### Check Reference

      `specs/methodology/rule-checks/shoal.md § Shoal`

      ## Another

      ### Check Reference

      `specs/methodology/rule-checks/shoal.md § Shoal`
      ```

  - **Fixture:** shoal-missing \
    **Holds:** a reference to a missing group \
    **Snippet:**

      ```markdown
      ## Shoal

      ### Check Reference

      `specs/methodology/rule-checks/shoal.md § Missing`
      ```

  - **Fixture:** shoal-empty \
    **Holds:** a Check Reference without a citation \
    **Snippet:**

      ```markdown
      ## Shoal

      ### Check Reference
      ```

  - **Fixture:** group-valid \
    **Holds:** one named check of Shoal \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/methodology/shoal.md § Shoal`

      ### Script Checks

      **Records:**
        - **Name:** visible
      ```

  - **Fixture:** group-empty \
    **Holds:** a group without checks \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/methodology/shoal.md § Shoal`
      ```

  - **Fixture:** group-wrong \
    **Holds:** a group citing a different owner \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/methodology/shoal.md § Unrelated`

      ### Script Checks

      **Records:**
        - **Name:** visible
      ```

  - **Fixture:** group-sections \
    **Holds:** two sections of script checks \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/methodology/shoal.md § Shoal`

      ### Script Checks

      **Records:**
        - **Name:** visible

      ### Script Checks

      **Records:**
        - **Name:** visible
      ```

  - **Fixture:** group-both-types \
    **Holds:** a Script Check and a Semantic Check with the same name \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/methodology/shoal.md § Shoal`

      ### Script Checks

      **Records:**
        - **Name:** visible

      ### Semantic Checks

      **Records:**
        - **Name:** visible
      ```

  - **Fixture:** group-nested-name \
    **Holds:** a record in place of a check's name \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/methodology/shoal.md § Shoal`

      ### Script Checks

      **Records:**
        - **Name:**
            - **Key:** visible
      ```

  - **Fixture:** group-names \
    **Holds:** two records sharing one name \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/methodology/shoal.md § Shoal`

      ### Script Checks

      **Records:**
        - **Name:** visible

        - **Name:** visible
      ```

  - **Fixture:** group-orphan \
    **Holds:** a record section without a governing rule \
    **Snippet:**

      ```markdown
      ### Script Checks

      **Records:**
        - **Name:** visible
      ```

  - **Fixture:** coast-coverage \
    **Holds:** Skill form enforcing Coast \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Skill form | `canon-specs` | `specs/AGENTS.md § Coast` |
      ```

  - **Fixture:** coast-principles \
    **Holds:** Principles held enforcing Coast \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Principles held | `canon-specs` | `specs/AGENTS.md § Coast` |
      ```

  - **Fixture:** coast-rules \
    **Holds:** two rules with distinct references \
    **Snippet:**

      ```markdown
      ## Coast

      ### Shoal

      Rule.

      #### Check Reference

      `specs/methodology/rule-checks/shoal.md § Shoal`

      ### Reef

      Rule.

      #### Check Reference

      `specs/methodology/rule-checks/reef.md § Reef`
      ```

  - **Fixture:** coast-single \
    **Holds:** a single child of Coast with a reference \
    **Snippet:**

      ```markdown
      ## Coast

      ### Shoal

      #### Check Reference

      `specs/methodology/rule-checks/shoal.md § Shoal`
      ```

  - **Fixture:** reef-former \
    **Holds:** the Reef group with former \
    **Snippet:**

      ```markdown
      ## Reef

      **Rule.** `specs/AGENTS.md § Coast § Reef`

      ### Script Checks

      **Records:**
        - **Name:** former
      ```

  - **Fixture:** shoal-former \
    **Holds:** the Shoal group with former \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/AGENTS.md § Coast § Shoal`

      ### Script Checks

      **Records:**
        - **Name:** former
      ```

  - **Fixture:** shoal-current \
    **Holds:** the Shoal group with current \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/AGENTS.md § Coast § Shoal`

      ### Script Checks

      **Records:**
        - **Name:** current
      ```

  - **Fixture:** shoal-later \
    **Holds:** the Shoal group with later \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/AGENTS.md § Coast § Shoal`

      ### Script Checks

      **Records:**
        - **Name:** later
      ```

  - **Fixture:** shoal-siblings \
    **Holds:** the Shoal group with current and unrelated \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/AGENTS.md § Coast § Shoal`

      ### Script Checks

      **Records:**
        - **Name:** current
        - **Name:** unrelated
      ```

  - **Fixture:** shoal-old \
    **Holds:** the old wording of the semantic check \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/AGENTS.md § Coast § Shoal`

      ### Semantic Checks

      Old
      ```

  - **Fixture:** shoal-new \
    **Holds:** the new wording of the semantic check \
    **Snippet:**

      ```markdown
      ## Shoal

      **Rule.** `specs/AGENTS.md § Coast § Shoal`

      ### Semantic Checks

      New
      ```

  - **Fixture:** test-bread \
    **Holds:** a Python test citing the bread group \
    **Snippet:**

      ```python
      # @canon-spec: specs/methodology/rule-checks/bread.md § Proving § Script Checks [Name: loaf-proved-an-hour]
      def test_time():
          pass
      ```

  - **Fixture:** test-rolls \
    **Holds:** a Python test citing the rolls group \
    **Snippet:**

      ```python
      # @canon-spec: specs/methodology/rule-checks/rolls.md § Proving § Script Checks [Name: loaf-proved-an-hour]
      def test_time():
          pass
      ```
