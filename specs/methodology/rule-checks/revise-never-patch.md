## Revise, Never Patch

**Rule.** [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch)

### Semantic Checks

**Records:**
  - **Name:** change-revised-whole \
    **Tests:** each change, read against what it replaced, is made as the governing section has a change revised. It rewrites whole the unit holding what it alters, and each other unit stating what that unit states. It wedges no clause, exception, condition on one path or case beside what stood. It rewrites no unit separate from those, a kept history's earlier records among them \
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
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Principles held
      - [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) Revise, Never Patch

    **Unit:** per change

  - **Name:** case-decided-whole \
    **Tests:** each fix deciding a case, read against what it replaced, revises the whole rule or section that should decide it and every case like it, and names no case, as the governing section has a case decided \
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
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Principles held
      - [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) Revise, Never Patch

    **Unit:** per fix

  - **Name:** unit-reads-as-written \
    **Tests:** each unit of text reads as written in one sitting rather than amended, as the governing section has a revision read. The check applies where the text a change replaced cannot be read \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Principles held
      - [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) Revise, Never Patch

    **Unit:** per unit
