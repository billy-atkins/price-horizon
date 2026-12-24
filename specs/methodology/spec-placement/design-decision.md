## Design Decision

A Design Decision preserves the judgment behind a standing choice. Explain the capability where you describe it. A reader who skips the decision must still understand the spec. A rule there states its why where [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why) has one owed.

Use [`§ Design Decision § What Earns a Design Decision`](#what-earns-a-design-decision) to decide which choices to record. The same test applies to a choice made in a design discussion or in settling an open question under [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question). Write the record as [`specs/methodology/spec-style/what-a-finished-spec-reads-like.md § What a Finished Spec Reads Like`](/specs/methodology/spec-style/what-a-finished-spec-reads-like.md#what-a-finished-spec-reads-like) has a spec written.

Keep the record in the file that owns the choice under [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact). Put it in the file's `Design Decisions` section. Cite the record by name where the alternative would occur to a reader. When no single passage raises the question, use a name that identifies the choice to a reader scanning the section. Cite the record in code only where permitted by [`specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed`](/specs/methodology/sourcing-and-citation/which-citations-are-allowed.md#which-citations-are-allowed).

Keep the decision current while the choice stands. When it ceases to qualify, remove the record and its citations. Remove the section when it is empty.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Decisions \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | a short name identifying the choice |
| Rationale | false | true | | text | the choice, the plausible alternative and why the benefit justified what was given up, including any assumption whose change would warrant reconsideration |

### What Earns a Design Decision

Record the choice when the table returns true.
- **Consequential choice?** A reasonable designer could have chosen differently, with a material consequence for the system.
- **Out of place?** Explaining the deliberation would interrupt the description of the capability. Keep trade-offs that explain its behavior there under [`specs/methodology/spec-style/what-a-finished-spec-reads-like.md § Trade-offs Are Not Journey Language`](/specs/methodology/spec-style/what-a-finished-spec-reads-like.md#trade-offs-are-not-journey-language).
- **Likely to be needed?** A future designer is likely to need the reasoning to avoid reopening a settled question or undoing an intentional compromise.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Consequential choice?, Out of place?, Likely to be needed? \
**Default Output:** false

| Consequential choice? | Out of place? | Likely to be needed? | Record the choice? |
|---|---|---|---|
| true | true | true | true |
