## Test Fixtures

**Records:**
  - **Fixture:** ferry-header-scope-with-a-remark \
    **Holds:** a design document's header whose Scope is `canon-specs` followed by a remark in parentheses \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.0 \
      **Scope:** canon-specs (the canon)
      ```

  - **Fixture:** ferry-header-scope-of-the-canon \
    **Holds:** a design document's header whose Scope is `canon-specs` \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.0 \
      **Scope:** canon-specs
      ```

  - **Fixture:** ferry-header-without-a-scope \
    **Holds:** a design document's header holding no Scope \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.0
      ```

  - **Fixture:** ferry-diagnosis-scope-in-two-blocks \
    **Holds:** a diagnosis whose Scope holds its Question, a sentence, and then its Answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      ## Scope

      **Question:** Is the scope too narrow?

      The guide was read whole.

      **Answer:** It is not.
      ```

  - **Fixture:** pending-review \
    **Holds:** a pending validation for review with no outcome \
    **Snippet:**

      ```json
      {"purpose": "review"}
      ```

  - **Fixture:** pending-approval \
    **Holds:** a pending validation for approval with no outcome \
    **Snippet:**

      ```json
      {"purpose": "approval"}
      ```

  - **Fixture:** pending-passed-review \
    **Holds:** a pending validation for review recording a pass \
    **Snippet:**

      ```json
      {"purpose": "review", "outcome": "passed"}
      ```
