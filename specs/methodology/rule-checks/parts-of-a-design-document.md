## Parts of a Design Document

**Rule.** [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)

### Semantic Checks

**Records:**
  - **Name:** plan-cites-what-it-keeps \
    **Tests:** a design's frame, its steps' Objectives and its Drafts cite the canon's home for each rule they rely on and leave as it is, and never state it again, as the governing section has the design cite it. A restatement is judged as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) judges one, a Draft's copy of the place it stands for aside. Each Approach principle relying on such a rule shows how the rule supports its conclusion, and the frame distinguishes its cases, as the governing section has them do \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Frame the change
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Write the design
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per design document

  - **Name:** out-of-scope-item-bounded \
    **Tests:** each item of a design's Out of Scope is something the design's own words could be read to include, and is of one of the kinds the governing section's Out of Scope row gives an item. It names where it goes only where that row has an item name it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per Out of Scope item

  - **Name:** purpose-holds-what-the-user-asked \
    **Tests:** a design's Purpose and its frame's Scope account for every intended benefit and leave out nothing asked for in the user's words, which its Source and its Steering Decisions quote. Where those words say all, every or everywhere, the Scope's cases and its research method hold what the governing section has them hold then \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Frame the change
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Write the design
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per design document
