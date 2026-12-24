## Penalty Rate

### Example of accruing a penalty across a rate change

#### Example Introductions

**Records:**
  - **Name:** penalty-rate \
    **Purpose:** Example to follow \
    **Expected Behavior:** Accrual uses the rate in force on every charged day and identifies an uncovered day.

#### Worked Example

A penalty rate changes within a period, and the example computes the penalty the period accrues. The rate in force is a function of the day, read as [`specs/methodology/modeling-constructs.md § Time`](/specs/methodology/modeling-constructs.md#time) has a value in force read. The penalty accrues day by day, each day at that day's rate. The period is therefore split at the change. The example is written whole, as a file would hold it:

```markdown
## Period Penalty

The penalty an overdue balance accrues over a period, each day at the penalty rate in force that day.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - balance
  - period start
  - period end
  - penalty rates

**Output:**
  - period penalty

**Runs When:** a period is closed

| Step | Action |
|---|---|
| 1 | Set period penalty to if period end <= period start then 0 else if count(penalty rate values(period start)) = 0 then null else sum(for i in 0..(period end - period start).days - 1 return balance * penalty rate values(period start + @"P1D" * i)[1] / 365) |
| 2 | End |

## Facts

**Records:**
  - **Name:** balance \
    **Type:** number \
    **Unit:** USD \
    **Means:** the overdue balance, unchanged over the period

  - **Name:** period start \
    **Type:** date \
    **Means:** the period's first day

  - **Name:** period end \
    **Type:** date \
    **Means:** the day after the period's last day

  - **Name:** penalty rates \
    **Type:** list<context<from: date, rate: number>> \
    **Means:** each yearly penalty rate and the date it took force from, one per effective date, in ascending date order

  - **Name:** penalty rate values \
    **Type:** function<date> -> list<number> \
    **Derivation:** function(day) if count(penalty rates[from <= day]) = 0 then [] else [penalty rates[from <= day][-1].rate] \
    **Means:** an empty list before the first effective date, otherwise a single yearly rate in force on the day

  - **Name:** period penalty \
    **Type:** number \
    **Unit:** USD \
    **Decimal Places:** 2 \
    **May Be Absent:** true \
    **Means:** the penalty the period accrues, absent if the first chargeable day has no rate
```

The balance is 1,000.00, and the period runs from `@"2024-03-01"` to `@"2024-04-01"`. The rate is 7.3% to March 15 and 10.95% from March 16. What the period accrues:

**Reference Key:** Days \
**Required:** Penalty

| Days | Rate | Penalty |
|---|---|---|
| March 1 to 15, 15 days | 0.073 | 3.00 |
| March 16 to 31, 16 days | 0.1095 | 4.80 |
| the period, 31 days | | 7.80 |

A spec could instead read the rate at the period's start alone, as `penalty rate values(period start)[1]`. The whole period would then take 0.073 and accrue 6.20. Which of the two a spec writes is the business's rule. The days its calls name say which, as [`specs/methodology/modeling-constructs.md § Time`](/specs/methodology/modeling-constructs.md#time) has it.

A period whose end is its start has no chargeable day and accrues zero. For any other period, an empty rate history leaves the penalty absent. So does a first effective date later than the first chargeable day.
