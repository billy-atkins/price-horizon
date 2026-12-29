## A Rule's What and Why

A rule's what describes its cases and the outcome of each. Its why identifies the facts that would change the rule if they changed.

Worked examples of a rule's why are collected in [`specs/methodology/examples/rule/why/`](/specs/methodology/examples/rule/why).

**What carries the why.** A rule's names, its terms and the way its cases are laid out usually show why it holds. Good code works the same way: its names and its structure carry what it does, and a comment says why only where they cannot. See example [`§ A Rule's What and Why § Example of a payment condition that explains itself`](#example-of-a-payment-condition-that-explains-itself).

**When a why is owed.** A why is owed only where a cold reader, reading the rule and the terms it uses, could not tell why it holds. Where the what shows the why, no why is written. A why the reader already knows is noise, and the next edit has to keep it true. Without a why it owes, a rule can fail quietly: an editor can keep the rule's words through a change and lose its intent. See example [`specs/methodology/examples/rule/why/receipt-retention.md § Receipt Retention § Example of explaining a receipt retention period`](/specs/methodology/examples/rule/why/receipt-retention.md#example-of-explaining-a-receipt-retention-period). Some kinds of rule never show their why, so each states it:
- a departure from a standard, which must give its `Why` under [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard`](/specs/methodology/sourcing-and-citation/external-reference.md#a-mapping-onto-a-standard);
- a constitutional principle, which must state its reason under [`specs/methodology/scope/admitting-a-constitutional-principle.md § Constitutional Principle Eligibility`](/specs/methodology/scope/admitting-a-constitutional-principle.md#constitutional-principle-eligibility);
- a Decision Table with a hit policy other than Unique, which must explain the choice of policy under [`specs/methodology/modeling-constructs.md § Constructs § Decision Table`](/specs/methodology/modeling-constructs.md#decision-table).

**Who uses the why.** An editor uses the facts in the why to preserve the rule's intent through a change. A reader uses them to judge a case the rule does not list. Either can tell whether those facts still hold. See example [`§ A Rule's What and Why § Example of giving a reason without the deciding fact`](#example-of-giving-a-reason-without-the-deciding-fact). See example [`specs/methodology/examples/rule/why/receipt-retention.md § Receipt Retention § Example of explaining a receipt retention period`](/specs/methodology/examples/rule/why/receipt-retention.md#example-of-explaining-a-receipt-retention-period).

**Where a why sits.** A why stands with what it explains. An edit to that text then finds its why beside it, and no other edit reaches the why. A construct's `Why` field holds what no row shows: a fact the rule leaves out on purpose, why the rule exists where its purpose is not evident, or why its Default Output is what it is. Under a hit policy other than Unique, a Decision Table's `Why` holds the facts of the table that made that hit policy the better one. A later editor can then tell whether they still hold. Where each why sits:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** What the why explains \
**Annotations:** Examples

| What the why explains | Where it sits | Examples |
|---|---|---|
| a case in prose | a sentence of its own, after the case, or a clause of the case's own sentence where [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose) lets a sentence carry its reason | See example [`§ A Rule's What and Why § Example of combining a retention case with its reason`](#example-of-combining-a-retention-case-with-its-reason). See example [`specs/methodology/examples/rule/why/receipt-retention.md § Receipt Retention § Example of explaining a receipt retention period`](/specs/methodology/examples/rule/why/receipt-retention.md#example-of-explaining-a-receipt-retention-period). |
| one row of a table | the row's `Why` cell, the column [`specs/methodology/modeling-constructs.md § Constructs § Tabular Construct`](/specs/methodology/modeling-constructs.md#tabular-construct) has a construct's table take | See example [`specs/methodology/examples/rule/why/expense-approval.md § Expense Approval § Example of explaining an expense approval row`](/specs/methodology/examples/rule/why/expense-approval.md#example-of-explaining-an-expense-approval-row). |
| a construct as a whole, a record type's among them | its `Why` field, which every construct has ([`specs/methodology/modeling-constructs.md § Constructs § Construct`](/specs/methodology/modeling-constructs.md#construct)) | See example [`specs/methodology/examples/rule/why/refund-route.md § Refund Route § Example of explaining a refund routing policy`](/specs/methodology/examples/rule/why/refund-route.md#example-of-explaining-a-refund-routing-policy). See example [`specs/methodology/examples/rule/why/invoice-lines.md § Invoice Lines § Example of explaining invoice constraints`](/specs/methodology/examples/rule/why/invoice-lines.md#example-of-explaining-invoice-constraints). See example [`specs/methodology/examples/rule/why/discount-applied.md § Discount Applied § Example of explaining discount precedence`](/specs/methodology/examples/rule/why/discount-applied.md#example-of-explaining-discount-precedence). |

**At a citing place.** The why a place citing a rule may owe is why the rule matters there. It is owed where a reader of that place alone could not tell it. [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) sets where the citing place states it.

### Example of a payment condition that explains itself

#### Example Introductions

**Records:**
  - **Name:** a-payment-condition-that-explains-itself \
    **Purpose:** Example to follow \
    **Expected Behavior:** Let the receipt requirement show what evidence the claimant must supply.

#### Specimen

"A claim is paid only once its receipt is attached."

### Example of giving a reason without the deciding fact

#### Example Introductions

**Records:**
  - **Name:** giving-a-reason-without-the-deciding-fact \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Name the fact that determines the retention period. \
    **Warning Sign:** The reason gives no source for the seven-year period. \
    **Consequence:** An editor cannot tell when the retention period should change.

#### Specimen

"Keep the receipt for seven years because it is required."

### Example of combining a retention case with its reason

#### Example Introductions

**Records:**
  - **Name:** combining-a-retention-case-with-its-reason \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Place the reason in its own sentence after the case, or join it with a word that marks it as the reason. \
    **Warning Sign:** No word marks the audit window as the reason for the seven years. \
    **Consequence:** An editor may take the audit window for part of the rule.

#### Specimen

"A receipt is kept for seven years, the longest the tax authority may audit a return."
