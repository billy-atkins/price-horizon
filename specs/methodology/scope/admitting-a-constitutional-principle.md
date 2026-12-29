## Constitutional Principle Eligibility

Judge a proposed constitutional principle or amendment on its own terms, including every exception it makes. A conflict elsewhere in the canon does not count against the proposal.
- **Universal?** The rule holds for every change to every file in scope, with no exception.
- **Binding rules of every kind?** The rule binds specification rules and operating rules alike, what the files hold and how the work on them is done. A rule reaching only one kind answers false.
- **Held?** The rule is held, never weighed against the work in hand.
- **Guarding against a pull?** The rule guards against a pull agents give in to.
- **Brief with its why?** The rule is stated briefly, with its why.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Universal?, Binding rules of every kind?, Held?, Guarding against a pull?, Brief with its why? \
**Default Output:** keeps its home below the principles \
**Why:** Importance is left out of the questions on purpose. However much rests on a rule, its importance alone earns it no place among the principles.

| Universal? | Binding rules of every kind? | Held? | Guarding against a pull? | Brief with its why? | Stands |
|---|---|---|---|---|---|
| true | true | true | true | true | may be admitted among the principles |

An admission or amendment stands on its own. The change states the principle as admitted or amended. It cites each check wherever a review or skill must run it. It brings no other passage into line.

Keeping migration separate lets reviewers judge the principle on its merits without also deciding how to resolve each conflict.

Every passage below the principles that conflicts with the new or amended principle is aligned afterward. The user hands on that migration as a separate design or a follow-up ([`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own)). Until then, [`specs/AGENTS.md § Constitutional Principles`](/specs/AGENTS.md#constitutional-principles) determines which rule governs new work.

### Semantic Checks

**Records:**
  - **Name:** principle-meets-the-requirements \
    **Tests:** each constitutional principle, read as stated, its own text and every exception it makes, meets every requirement this section gives a rule to be one \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Principles held

    **Unit:** per principle

  - **Name:** principle-admitted-by-its-own-change \
    **Tests:** each admission or amendment meets this section's requirements for a standalone change, including the statement of the principle, citations where its checks run and separate migration of conflicting passages \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval

    **Unit:** per change
