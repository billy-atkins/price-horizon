## Settlement Dates

### Example of settling a trade across nonworking days

#### Example Introductions

**Records:**
  - **Name:** settlement-dates \
    **Purpose:** Example to follow \
    **Expected Behavior:** The business calendar determines settlement dates consistently across nonworking days.

#### Worked Example

The example computes a trade's settlement date and a coupon's payment date. Each is counted on a calendar of business days. The trade settles two business days after it is made, and weekends and the calendar's holidays are passed over. A coupon date that is no business day moves by the convention MODFOLLOWING, which [`specs/methodology/expressions.md § Expressions § FEEL § The Canon's Functions § Time`](/specs/methodology/expressions.md#time) defines. The example is written whole, as a file would hold it:

```markdown
## Trade Dates

A trade's settlement date and its coupon's payment date.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - trade date
  - coupon date
  - trading calendar

**Output:**
  - settlement date
  - payment date

**Runs When:** a trade is booked

| Step | Action |
|---|---|
| 1 | Set settlement date to add business days(trade date, 2, trading calendar) |
| 2 | Set payment date to adjust(coupon date, "MODFOLLOWING", trading calendar) |
| 3 | End |

## Facts

**Records:**
  - **Name:** trade date \
    **Type:** date \
    **Means:** the date the trade was made

  - **Name:** coupon date \
    **Type:** date \
    **Means:** the date the coupon falls due by its schedule, before any move to a business day

  - **Name:** trading calendar \
    **Type:** context<weekend: list<number>, holidays: list<date>> \
    **Means:** the market's business days. The weekend is Saturday and Sunday, `[6, 7]`. The holidays are the dates the market closes for

  - **Name:** settlement date \
    **Type:** date \
    **Means:** the date the trade settles

  - **Name:** payment date \
    **Type:** date \
    **Means:** the date the coupon is paid
```

The dates each step gives, where the calendar's holidays are December 25 and 26, 2024:

**Reference Key:** Input \
**Required:** Gives

| Input | Gives |
|---|---|
| a trade date of `@"2024-12-23"`, a Monday | a settlement date of 2024-12-27, the holidays passed over |
| a coupon date of `@"2024-08-31"`, a Saturday | a payment date of 2024-08-30, the following business day falling in September |
| a coupon date of `@"2024-12-25"`, a holiday | a payment date of 2024-12-27 |
