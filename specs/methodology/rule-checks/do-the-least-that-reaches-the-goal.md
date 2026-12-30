## Do the Least That Reaches the Goal

**Rule.** [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal`](/specs/AGENTS.md#do-the-least-that-reaches-the-goal)

### Semantic Checks

**Records:**
  - **Name:** change-is-the-least \
    **Tests:** each change, read against the goal it serves and the work around it, is the least the governing section asks. It holds nothing the goal does not need. It adds nothing where something that already exists does the job. It holds no group of parts that one part doing their work would replace. The work that made the change, read from the record that work left, took no step the goal did not need \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`
      - `documentation`
      - `other`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Check what you wrote, then the post-apply review, the audit and the commit
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Check what you wrote, then the post-apply review, the audit and the commit

    **Unit:** per change

  - **Name:** unit-has-no-excess \
    **Tests:** the unit contains no part the assigned evidence shows serves no requirement, repeats work already available or belongs to a group one part could replace while preserving every required result. A finding identifies the excess and what must still hold. A goal or history outside the reading proves nothing either way \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Principles held
      - [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) Do the Least That Reaches the Goal

    **Unit:** per unit
