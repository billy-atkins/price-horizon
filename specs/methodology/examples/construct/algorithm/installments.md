## Installment Schedule

### Example of calculating the unpaid installment total

#### Example Introductions

**Records:**
  - **Name:** installments \
    **Purpose:** Example to follow \
    **Expected Behavior:** The schedule gives each period its share and reports the total still due, including zero.

#### Worked Example

A schedule's installments, each period given its share of the rate by a Decision Table, in a system holding 19 significant digits and rounding money half up, written whole as a file would hold it:

```markdown
### Installments

A schedule's installments, each period's share of the rate applied to its balance, and the total still due.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - periods
  - rate

**Output:**
  - periods
  - total due

**Runs When:** the lender issues or rebuilds the schedule \
**Precision:** 19 \
**Rounding Mode:** half up

| Step | Action |
|---|---|
| 1 | For each period of periods, by period.number ascending, gathering period into periods: steps 2 to 4 |
| 2 | Run `§ Period Share` with Days as (period.due date - period.from date).days, with Annual rate as rate, giving Share as share |
| 3 | Set installment to period.opening balance * share |
| 4 | Set period.installment to installment |
| 5 | Set total due to sum(append(for p in periods[not(settled(item))] return p.installment - p.paid, 0)) |
| 6 | End |

#### Facts

**Records:**
  - **Name:** periods \
    **Type:** list<context<number: number, from date: date, due date: date, opening balance: number, paid: number, installment: number>> \
    **Means:** the schedule's periods, each with a nonnegative paid amount from posted payments, zero before any payment

  - **Name:** installment \
    **Type:** number \
    **Decimal Places:** 2 \
    **Means:** a period's installment, held to cents

  - **Name:** settled \
    **Type:** function<context> -> boolean \
    **Derivation:** function(period) period.paid >= period.installment \
    **Means:** whether a period has nothing left to pay

  - **Name:** rate \
    **Type:** number \
    **Means:** the annual rate as a fraction, with periods of zero or more days

  - **Name:** share \
    **Type:** number \
    **Means:** the share of the annual rate returned for this period

  - **Name:** total due \
    **Type:** number \
    **Decimal Places:** 2 \
    **Means:** the sum of the unpaid installments

### Period Share

The fraction of the annual rate for the period on an actual-days, 365-day basis.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Days, Annual rate \
**Computed:** Share

| Days | Annual rate | Share |
|---|---|---|
| - | - | Days * Annual rate / 365 |
```

For one period of 30 days, a balance of 1,000.00 and an annual rate of 0.073, the share is 0.006. The installment is 6.00. With no payment the total due is 6.00. Rebuilding with 2.00 already paid leaves 4.00 due. Rebuilding after payment of 6.00 or more leaves zero due. Each period supplies its opening balance and dates. Period Share returns its fraction of the annual rate. The installment is rounded to cents before the total is calculated. An empty schedule and a schedule with no unpaid installments both give zero.
