## Installment Overdue

### Example of moving an installment into collection

#### Example Introductions

**Records:**
  - **Name:** installment-overdue \
    **Purpose:** Example to follow \
    **Expected Behavior:** The overdue trigger fires under its stated time and installment conditions.

#### Worked Example

An installment of a loan runs from due to paid or written off, and each kind of time trigger moves it. It falls overdue at an absolute instant, the close of its due date in New York. It goes to collection by relative time, once 30 days pass in overdue. It is written off once 60 business days pass in collection. That trigger is a condition on the business date, a clock other than the wall clock. The 60 days are counted from the business date the move to collection records. The installment is paid once its balance reaches zero, a condition too. The example is written whole, as a file would hold it:

```markdown
## Installment

An installment of a loan, from due to paid or written off.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| due | owed, its due date not yet closed | true | false |
| overdue | owed past the close of its due date | false | false |
| in collection | handed to collection, owed 30 days past due | false | false |
| paid | paid in full | false | true |
| written off | written off unpaid | false | true |

**Table Name:** Transitions

| From | To | Trigger | Effect |
|---|---|---|---|
| due | paid | when balance <= 0 | none |
| due | overdue | at date and time(due date, @"17:00:00@America/New_York") | none |
| overdue | paid | when balance <= 0 | none |
| overdue | in collection | after @"P30D" | `§ Collection Start` |
| in collection | paid | when balance <= 0 | none |
| in collection | written off | when business date >= add business days(collection began, 60, trading calendar) | none |

## Collection Start

The business date an installment goes to collection, recorded as it goes.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - business date

**Output:**
  - collection began

**Runs When:** `§ Installment`

| Step | Action |
|---|---|
| 1 | Set collection began to business date |
| 2 | End |

## Facts

**Records:**
  - **Name:** balance \
    **Type:** number \
    **Unit:** USD \
    **Means:** what is still owed on the installment

  - **Name:** due date \
    **Type:** date \
    **Means:** the installment's due date

  - **Name:** business date \
    **Type:** date \
    **Means:** the business date the lender's close of business last closed, a clock its job advances, in New York

  - **Name:** trading calendar \
    **Type:** context<weekend: list<number>, holidays: list<date>> \
    **Means:** the lender's business days. The weekend is Saturday and Sunday. The holidays are the bank holidays the lender keeps

  - **Name:** collection began \
    **Type:** date \
    **May Be Absent:** true \
    **Means:** the business date the installment went to collection
```

The fall overdue reads the wall clock at 17:00 in New York, a date and time in that zone. The due date alone would stand for its midnight UTC, as [`specs/methodology/expressions.md § Expressions § FEEL § Its Values`](/specs/methodology/expressions.md#its-values) has a date read. The effect of the move to collection records the business date the write-off counts from. The write-off is taken the moment the business date reaches the 60th business day after it. A payment clearing the balance pays the installment from any state it is owed in.
