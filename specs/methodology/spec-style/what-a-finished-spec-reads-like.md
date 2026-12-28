## What a Finished Spec Reads Like

A finished spec describes a destination. The conversation that produced it stays out of it. A reader arriving cold has seen no draft, discussion or rejected alternative that came before. That reader should be able to read any sentence and take it at face value.

Content that only makes sense to someone present for the discussion that produced it does not belong in a spec. That holds however useful the content was to sort out at the time.

[`§ What a Finished Spec Reads Like § Drafting Residue Patterns`](#drafting-residue-patterns) gives the patterns such content takes.

### Drafting Residue Pattern

A Drafting Residue Pattern is one way a draft or its discussion shows in a finished spec. It is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)), its records standing in [`§ What a Finished Spec Reads Like § Drafting Residue Patterns`](#drafting-residue-patterns):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Drafting Residue Patterns \
**Reference Key:** Pattern

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Pattern | true | true | | text | what the text does, in a few words |
| Phrases | false | false | none | text | phrases that show the pattern, as a list, each in double quotes |
| Instead | false | true | | text | what the text does in its place |

### Drafting Residue Patterns

**Records:**
  - **Pattern:** Meta-commentary about the act of writing \
    **Phrases:**
      - "worth stating plainly,"
      - "worth being explicit about,"
      - "a principle worth stating rather than leaving implicit"

    **Instead:** state the principle, without narrating the decision to state it. See example [`§ What a Finished Spec Reads Like § Example of announcing that a principle is worth stating`](#example-of-announcing-that-a-principle-is-worth-stating).

  - **Pattern:** Arguing against an alternative the document never proposed \
    **Instead:** state what was chosen and why it is right, on its own terms. See example [`§ Trade-offs Are Not Journey Language § Example of rejecting an unmentioned technology`](#example-of-rejecting-an-unmentioned-technology).

  - **Pattern:** Referencing the document's own revision history \
    **Phrases:**
      - "as discussed,"
      - "this corrects an earlier version,"
      - "now formalized,"
      - "the same way the current one did"

    **Instead:** state the spec's current state alone. See example [`§ What a Finished Spec Reads Like § Example of referring to a drafting discussion`](#example-of-referring-to-a-drafting-discussion).

  - **Pattern:** Hedged framing left over from drafting \
    **Phrases:**
      - "for now,"
      - "at this point,"

    **Instead:** state a final decision as final. Record an open one as an open question ([`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question)) instead of hedging it inside settled prose. See example [`§ What a Finished Spec Reads Like § Example of hedging a settled decision`](#example-of-hedging-a-settled-decision).

### Example of announcing that a principle is worth stating

#### Example Introductions

**Records:**
  - **Name:** narrated-principle \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** The spec states its principle directly. \
    **Warning Sign:** The opening comments on the act of writing. \
    **Consequence:** Readers must pass through the author's commentary to reach the rule.

#### Specimen

A sentence starts with "worth stating plainly" before stating the principle.

### Example of referring to a drafting discussion

#### Example Introductions

**Records:**
  - **Name:** draft-history-in-the-spec \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** A settled decision can be read by someone who saw no earlier draft. \
    **Warning Sign:** The words presuppose a discussion unavailable to a new reader. \
    **Consequence:** A reader cannot tell what earlier agreement the text relies on.

#### Specimen

The sentence opens with "as discussed".

### Example of hedging a settled decision

#### Example Introductions

**Records:**
  - **Name:** hedged-decision \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** A settled decision reads as settled. \
    **Warning Sign:** The qualifier suggests an unrecorded future change. \
    **Consequence:** A reader cannot distinguish the adopted rule from an open question.

#### Specimen

The passage attaches "for now" to an adopted decision.

## Trade-offs Are Not Journey Language

[`§ What a Finished Spec Reads Like`](#what-a-finished-spec-reads-like) is not a rule against explaining trade-offs. An engineering trade-off belongs in the spec with its why, written as [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why) has a why written. It teaches a reader how to make the same kind of call correctly in a new situation.

For additional reasoning a future designer may need when considering an alternative, apply [`specs/methodology/spec-placement/design-decision.md § Design Decision`](/specs/methodology/spec-placement/design-decision.md#design-decision).

### Which Comparisons Pass

A comparison passes or fails by its answers to the questions:
- **States a timeless principle?** The comparison states a design principle a cold reader can apply elsewhere.
- **Drawn against a live question?** The document itself gives the reader a reason to ask about the other side of the comparison. The reader could plausibly have arrived at it alone, or would otherwise take the one thing for the other. Whether an author once considered it does not matter.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** States a timeless principle?, Drawn against a live question? \
**Annotations:** Why

| States a timeless principle? | Drawn against a live question? | Comparison | Why |
|---|---|---|---|
| true | - | passes | |
| false | true | passes | |
| false | false | fails | it makes sense only to someone who watched the alternative get proposed and rejected |

See example [`§ Trade-offs Are Not Journey Language § Example of a comparison that transfers to a new schema decision`](#example-of-a-comparison-that-transfers-to-a-new-schema-decision). See example [`§ Trade-offs Are Not Journey Language § Example of choosing a DAG for an acyclic process`](#example-of-choosing-a-dag-for-an-acyclic-process). See example [`§ Trade-offs Are Not Journey Language § Example of rejecting an unmentioned technology`](#example-of-rejecting-an-unmentioned-technology).

### Example of a comparison that transfers to a new schema decision

#### Example Introductions

**Records:**
  - **Name:** transferable-schema-comparison \
    **Purpose:** Example to follow \
    **Expected Behavior:** A comparison explains a choice the reader can make in another design.

#### Specimen

The sales report groups transactions by product category. In the star schema, one join from a sale to its product supplies the category. A snowflake puts category in a separate table and requires another join. The reporting team chooses the star because category changes rarely and every report needs it. A team that updates a shared category hierarchy frequently can weigh the repeated attributes differently.

### Example of choosing a DAG for an acyclic process

#### Example Introductions

**Records:**
  - **Name:** dag-for-an-acyclic-process \
    **Purpose:** Example to follow \
    **Expected Behavior:** A comparison uses a property of the process to explain the model choice.

#### Specimen

A nightly report loads its sources, joins them and publishes the result. Each task runs once, when the tasks it waits for are done, and none is returned to. A DAG states exactly that, what each task waits for. A State Machine states which status a thing may move to next, a move back among them. The report has no status to return to, so the design chooses the DAG. A process sending rejected work back to an earlier status needs the State Machine.

### Example of rejecting an unmentioned technology

#### Example Introductions

**Records:**
  - **Name:** unsupported-rejection \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** A comparison addresses an alternative the document gives its reader reason to consider. \
    **Warning Sign:** The rejection is the reader's first encounter with that alternative. \
    **Consequence:** The comparison relies on a discussion the reader did not see.

#### Specimen

The document excludes a technology it has never introduced.
