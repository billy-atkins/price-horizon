## Work for the Outcome

**Rule.** [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome)

### Semantic Checks

**Records:**
  - **Name:** fix-removes-what-the-finding-reports \
    **Tests:** each fix made for a check's finding, read against the finding and against what it replaced, changes the work so that what the finding reports no longer holds, and never only what makes the check stop reporting it. A fix that only rewords the evidence, or narrows the check's input, scope, fixture or expected result, changes only what makes the check stop reporting. The check holds each fix to what the governing section has a fix remove \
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

    **Unit:** per fix

  - **Name:** check-stated-as-serving-the-work \
    **Tests:** each passage saying what a check, a reviewer, a finding or a count of findings is to an agent's work states it as the governing section has every such passage state it, as serving the result the work is for. It sets no agent against a check. It states no finding as a loss. It states no count as a score against whoever made the work \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`
      - `documentation`
      - `other`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Principles held

    **Unit:** per passage

  - **Name:** builder-answers-for-its-work \
    **Tests:** the record of how each finding was settled shows the builder working as the governing section has it work. It looks for the finding's cause in the builder's own work first, and names plainly each lapse found there. It solves each problem the builder's role gives it. It brings the user only a call the user is given \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Check what you wrote, then the post-apply review, the audit and the commit
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Check what you wrote, then the post-apply review, the audit and the commit

    **Unit:** per finding
