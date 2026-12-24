## Monthly Due Dates

### Example of calculating a monthly due date series

#### Example Introductions

**Records:**
  - **Name:** monthly-due-dates \
    **Purpose:** Example to follow \
    **Expected Behavior:** Each rule returns the promised number of dates and preserves the stated first due date.

#### Worked Example

The example computes a loan's monthly due dates by each rule a lender may hold. Each rule is exact, and which one a loan follows is the lender's to say. Under the chained rule, each date is a month after the one before. Under the anchored rule, each date is the first date plus a whole number of months. Under the month-end rule, the first due date stands and later installments fall on their month's last day. [`specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time`](/specs/methodology/expressions.md#arithmetic-and-time) says how a date is pinned where a month lacks its day. The example is written whole, as a file would hold it:

```markdown
## Due Dates

A loan's installments' due dates, a month apart, by each of the rules a lender may hold.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - first due date
  - term

**Output:**
  - chained due dates
  - anchored due dates
  - month-end due dates

**Runs When:** the loan is disbursed

| Step | Action |
|---|---|
| 1 | Set chained due dates to if term = 0 then [] else for i in 1..term return if i = 1 then first due date else partial[-1] + @"P1M" |
| 2 | Set anchored due dates to if term = 0 then [] else for i in 0..term - 1 return first due date + @"P1M" * i |
| 3 | Set month-end due dates to if term = 0 then [] else for i in 0..term - 1 return if i = 0 then first due date else last day of month(first due date + @"P1M" * i) |
| 4 | End |

## Facts

**Records:**
  - **Name:** first due date \
    **Type:** date \
    **Means:** the first installment's due date

  - **Name:** term \
    **Type:** number \
    **Values:** >= 0 \
    **Means:** the number of installments, a whole number

  - **Name:** chained due dates \
    **Type:** list<date> \
    **Means:** each installment's due date, a month after the one before

  - **Name:** anchored due dates \
    **Type:** list<date> \
    **Means:** each installment's due date, on the first due date's day of its month, or its month's last day where the month lacks that day

  - **Name:** month-end due dates \
    **Type:** list<date> \
    **Means:** the agreed first due date followed by the last day of each later month
```

The dates each rule gives over a term of 4:

**Reference Key:** First Due Date, Rule \
**Required:** Due Dates

| First Due Date | Rule | Due Dates |
|---|---|---|
| `@"2024-01-31"` | chained | 2024-01-31, 2024-02-29, 2024-03-29, 2024-04-29 |
| `@"2024-01-31"` | anchored | 2024-01-31, 2024-02-29, 2024-03-31, 2024-04-30 |
| `@"2024-01-31"` | month-end | 2024-01-31, 2024-02-29, 2024-03-31, 2024-04-30 |
| `@"2024-02-29"` | chained | 2024-02-29, 2024-03-29, 2024-04-29, 2024-05-29 |
| `@"2024-02-29"` | anchored | 2024-02-29, 2024-03-29, 2024-04-29, 2024-05-29 |
| `@"2024-02-29"` | month-end | 2024-02-29, 2024-03-31, 2024-04-30, 2024-05-31 |

From January 31, the chained series stays on the 29th after February. The anchored series returns to each month's last day. From February 29, the anchored series has the 29th as its day. Only the month-end rule then keeps each date at its month's end. A program's loop that adds a month to the last date follows the chained rule.

For a first due date of June 15 and a term of two, the month-end dates are June 15 and July 31. For a zero term every list is empty.
