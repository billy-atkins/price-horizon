## Constitutional Principle Eligibility

**Rule.** [`specs/methodology/scope/admitting-a-constitutional-principle.md § Constitutional Principle Eligibility`](/specs/methodology/scope/admitting-a-constitutional-principle.md#constitutional-principle-eligibility)

### Semantic Checks

**Records:**
  - **Name:** principle-meets-the-requirements \
    **Tests:** each constitutional principle, read as stated, its own text and every exception it makes, meets every requirement the governing section gives a rule to be one \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Principles held

    **Unit:** per principle

  - **Name:** principle-admitted-by-its-own-change \
    **Tests:** each admission or amendment meets the governing section's requirements for a standalone change, including the statement of the principle, citations where its checks run and separate migration of conflicting passages \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval

    **Unit:** per change
