## Nightly Pricing Run

### Example of reviewing prices with missing costs

#### Example Introductions

**Records:**
  - **Name:** nightly-pricing \
    **Purpose:** Example to follow \
    **Expected Behavior:** A run either loads margins backed by a cost and reports how many, or reports that no load count is available.

#### Worked Example

A nightly pricing run, written whole as a file would hold it. The price and cost extracts are free at once. A check of the margins they give has a timeout. A person makes a review only where a margin is flagged. A load waits for the check and the review. A report runs however the load ended, and the run tolerates the report's own failure:

```markdown
## Nightly Pricing

The nightly pricing run: prices and costs extracted, margins checked and reviewed, then loaded and reported.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
**Runs When:** the nightly pricing run, at 02:00 on each business date, a missed run caught up on the next and a late run taken when it comes

| Task | Work | Depends On | Guard | Timeout | Tolerated |
|---|---|---|---|---|---|
| extract prices | `§ Price Extraction` | none | none | none | false |
| extract costs | `§ Cost Extraction` | none | none | none | false |
| check margins | `§ Margin Check` | extract prices, extract costs | none | @"PT30M" | false |
| review flagged | none, leaving margins | check margins | some m in margins satisfies m.flagged? | @"PT2H" | false |
| load | `§ Margin Load` | check margins, review flagged | none | none | false |
| report | `§ Report Run` | load ended | none | none | true |

The review of flagged margins is the pricing analyst's. The analyst resolves a flagged row by settling its missing or ambiguous cost, where it has one, and leaving exactly one numeric margin in the row. The review is complete once every flagged row is resolved. If the review's timeout passes first, the review fails and the load is unreached.

## Price Extraction

The night's valid prices, taken from the price feed.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - price feed

**Output:**
  - prices

**Runs When:** `§ Nightly Pricing`

| Step | Action |
|---|---|
| 1 | Set prices to price feed[valid?] |
| 2 | End |

## Cost Extraction

The night's valid costs, taken from the cost feed.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - cost feed

**Output:**
  - costs

**Runs When:** `§ Nightly Pricing`

| Step | Action |
|---|---|
| 1 | Set costs to cost feed[valid?] |
| 2 | End |

## Margin Check

Each sku's margin, flagged where it falls below the floor.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - prices
  - costs
  - floor

**Output:**
  - margins

**Runs When:** `§ Nightly Pricing`

| Step | Action |
|---|---|
| 1 | Set margins to for p in prices return {sku: p.sku, margin values: if count(costs[sku = p.sku]) = 1 then [p.price - costs[sku = p.sku][1].cost] else [], flagged?: if count(costs[sku = p.sku]) = 1 then p.price - costs[sku = p.sku][1].cost < floor else true} |
| 2 | End |

## Margin Load

The load of the reviewed margins, giving how many were written.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - margins

**Output:**
  - loaded

**Runs When:** `§ Nightly Pricing`

| Step | Action |
|---|---|
| 1 | Write the reviewed margins to the price store for this run |
| 2 | Set loaded to count(margins) |
| 3 | End |

## Report Run

The run's report of what it loaded for the business date.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - loaded
  - business date

**Output:**
  - report

**Runs When:** `§ Nightly Pricing`

| Step | Action |
|---|---|
| 1 | Set report to if loaded = null then {result: "no load count", priced date: business date} else {result: string(loaded), priced date: business date} |
| 2 | End |

## Facts

**Records:**
  - **Name:** business date \
    **Type:** date \
    **Means:** the date the run prices, the business date the nightly run is launched for, in the trading desk's zone

  - **Name:** price feed \
    **Type:** list<context<sku: string, price: number, valid?: boolean>> \
    **Means:** the night's prices as the feed delivers them

  - **Name:** cost feed \
    **Type:** list<context<sku: string, cost: number, valid?: boolean>> \
    **Means:** the night's costs as the feed delivers them

  - **Name:** prices \
    **Type:** list<context<sku: string, price: number>> \
    **Means:** the valid prices

  - **Name:** costs \
    **Type:** list<context<sku: string, cost: number>> \
    **Means:** the valid costs

  - **Name:** floor \
    **Type:** number \
    **Means:** the margin below which a sku is flagged

  - **Name:** margins \
    **Type:** list<context<sku: string, margin values: list<number>, flagged?: boolean>> \
    **Means:** each sku's margin values, empty when the matching cost is missing or ambiguous and otherwise holding one numeric margin. A missing margin or a margin below the floor is flagged

  - **Name:** loaded \
    **Type:** number \
    **May Be Absent:** true \
    **Means:** how many margins this run wrote, initially absent and set only by a completed load

  - **Name:** report \
    **Type:** context<result: string, priced date: date> \
    **Means:** the run's report, what it loaded and the business date it priced
```

With one price and no matching cost, the empty margin list flags the row for review. The analyst can supply the missing value before the review's timeout. Otherwise the review times out, the load is unreached and its count stays absent. A completed load of zero margins reports zero. A failed load has no count.
