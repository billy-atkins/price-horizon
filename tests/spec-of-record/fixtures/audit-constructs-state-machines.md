## Test Fixtures

**Records:**
  - **Fixture:** bakery-order \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order recorded in a fact whose Values list its four states, two transitions from placed on one trigger guarded by a question and its negation, a move to ready running an Algorithm as its effect, the Algorithm, and a Facts section declaring the order's status, whether it is paid and when it was baked \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected or cancelled.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Recorded In:** order status: `§ Facts [Name: order status]` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | ready | baked and waiting on the shelf | false | false |
      | collected | taken home by the customer | false | true |
      | cancelled | given up before it was collected | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Guard | Effect |
      |---|---|---|---|---|
      | placed | ready | the baker takes it from the oven | paid? | `§ Bake Stamp` |
      | placed | cancelled | the baker takes it from the oven | not(paid?) | none |
      | ready | collected | the customer collects it | none | none |

      ## Bake Stamp

      The moment an order's bread comes out of the oven, recorded as it does.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:** none \
      **Output:**
        - baked at

      **Runs When:** `§ Bread Order`

      | Step | Action |
      |---|---|
      | 1 | Set baked at to now() |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** order status \
          **Type:** string \
          **Values:** "placed", "ready", "collected", "cancelled" \
          **Means:** where the order stands

        - **Name:** paid? \
          **Type:** boolean \
          **Means:** whether the customer has paid for the order

        - **Name:** baked at \
          **Type:** date and time \
          **May Be Absent:** true \
          **Means:** when the order's bread came out of the oven
      ```

  - **Fixture:** bakery-order-effect-on-a-fact \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose move to ready gives as its Effect the citation of the Facts section, and a Facts section declaring when the order was baked \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | ready | baked and waiting on the shelf | false | false |
      | collected | taken home by the customer | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Effect |
      |---|---|---|---|
      | placed | ready | the baker takes it from the oven | `§ Facts` |
      | ready | collected | the customer collects it | none |

      ## Facts

      **Records:**
        - **Name:** baked at \
          **Type:** date and time \
          **May Be Absent:** true \
          **Means:** when the order's bread came out of the oven
      ```

  - **Fixture:** bakery-order-guard-on-a-word \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose two transitions from placed on one trigger test the loaf's crust for "burnt" and for "golden", and a Facts section declaring the crust with the Values "pale" and "golden" \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected or cancelled.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | ready | baked and waiting on the shelf | false | false |
      | collected | taken home by the customer | false | true |
      | cancelled | given up before it was collected | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Guard |
      |---|---|---|---|
      | placed | ready | the baker takes it from the oven | crust = "golden" |
      | placed | cancelled | the baker takes it from the oven | crust = "burnt" |
      | ready | collected | the customer collects it | none |

      ## Facts

      **Records:**
        - **Name:** crust \
          **Type:** string \
          **Values:** "pale", "golden" \
          **Means:** how the loaf's crust came out of the oven
      ```

  - **Fixture:** bakery-order-recorded-without-a-state \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order recorded in a fact whose Values list placed, ready and collected, its States table holding a fourth state, cancelled, and a Facts section declaring the order's status \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected or cancelled.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Recorded In:** order status: `§ Facts [Name: order status]` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | ready | baked and waiting on the shelf | false | false |
      | collected | taken home by the customer | false | true |
      | cancelled | given up before it was collected | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | placed | ready | the baker takes it from the oven |
      | placed | cancelled | the customer calls it off |
      | ready | collected | the customer collects it |

      ## Facts

      **Records:**
        - **Name:** order status \
          **Type:** string \
          **Values:** "placed", "ready", "collected" \
          **Means:** where the order stands
      ```

  - **Fixture:** bakery-order-overlapping-guards \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose two transitions from placed on one trigger are guarded by loaves of 2 or more and loaves of 5 or more, and a Facts section declaring how many loaves the order holds \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to boxed or bagged.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | boxed | packed in a box | false | true |
      | bagged | packed in a bag | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Guard |
      |---|---|---|---|
      | placed | boxed | the baker packs it | loaves >= 5 |
      | placed | bagged | the baker packs it | loaves >= 2 |

      ## Facts

      **Records:**
        - **Name:** loaves \
          **Type:** number \
          **Means:** how many loaves the order holds
      ```

  - **Fixture:** bakery-order-state-named-and \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose second state is named by the word and alone \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | and | baked and boxed | false | false |
      | collected | taken home by the customer | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | placed | and | the baker packs it |
      | and | collected | the customer collects it |
      ```

  - **Fixture:** bakery-order-guards-joined-by-or \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose two transitions from placed on one trigger are guarded by two tests of the loaves joined by `or`, and by the negation of the whole, and a Facts section declaring how many loaves the order holds \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to boxed or bagged.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | boxed | packed in a box | false | true |
      | bagged | packed in a bag | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Guard |
      |---|---|---|---|
      | placed | boxed | the baker packs it | loaves = 1 or loaves > 5 |
      | placed | bagged | the baker packs it | not(loaves = 1 or loaves > 5) |

      ## Facts

      **Records:**
        - **Name:** loaves \
          **Type:** number \
          **Means:** how many loaves the order holds
      ```

  - **Fixture:** bakery-order-guards-naming-rolls \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose two transitions from placed on one trigger are guarded by a test of the loaves joined by `or` to a test of the rolls, and by the negation of the whole, and a Facts section declaring how many loaves the order holds and no rolls \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to boxed or bagged.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | boxed | packed in a box | false | true |
      | bagged | packed in a bag | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Guard |
      |---|---|---|---|
      | placed | boxed | the baker packs it | loaves = 1 or rolls > 5 |
      | placed | bagged | the baker packs it | not(loaves = 1 or rolls > 5) |

      ## Facts

      **Records:**
        - **Name:** loaves \
          **Type:** number \
          **Means:** how many loaves the order holds
      ```

  - **Fixture:** bakery-order-closed-at-night \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose one transition is triggered by the words the shop closes, and a Facts section declaring how many loaves the order holds, how many a box takes and the order's pickup day \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to given away.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, waiting on the shelf | true | false |
      | given away | handed to the food bank | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | placed | given away | the shop closes |

      ## Facts

      **Records:**
        - **Name:** loaves \
          **Type:** number \
          **Means:** how many loaves the order holds

        - **Name:** box size \
          **Type:** number \
          **Means:** how many loaves a box takes

        - **Name:** pickup day \
          **Type:** date \
          **Means:** the day the customer said they would collect the order
      ```

  - **Fixture:** holiday-order-extending-the-bread-order \
    **Holds:** a file on a bakery's holiday orders: a State Machine extending the Bread Order of `specs/bakery/orders.md`, declaring no fact of its own, which takes an order from placed by two transitions on one trigger, each guarded by a comparison of the loaves with the box size, and by one at the pickup day with no guard, and whose Trigger Classes table gives a member to the class the shop closes, a trigger only the Bread Order takes \
    **Snippet:**

      ```markdown
      ## Holiday Order

      What a holiday order adds to a bread order.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Extends:** `specs/bakery/orders.md § Bread Order` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | boxed | packed in a box | false | true |
      | bagged | packed in a bag | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Guard |
      |---|---|---|---|
      | placed | boxed | the baker packs it | loaves >= box size |
      | placed | bagged | the baker packs it | loaves < box size |
      | placed | given away | at pickup day | none |

      **Table Name:** Trigger Classes

      | Member | Class |
      |---|---|
      | the holiday bell | the shop closes |
      ```

  - **Fixture:** bakery-order-wrapped-by-backticked-keys \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose two guards test the wrapping for box and for bag, a Basic Table of the wrappings, a box and a bag, each key in backticks, and a Facts section declaring the wrapping, its Values the table's citation \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to boxed or bagged.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | boxed | packed in a box | false | true |
      | bagged | packed in a bag | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Guard |
      |---|---|---|---|
      | placed | boxed | the baker packs it | wrapping = "box" |
      | placed | bagged | the baker packs it | wrapping = "bag" |

      ## Wrappings

      **Reference Key:** Wrapping \
      **Required:** Meaning

      | Wrapping | Meaning |
      |---|---|
      | `box` | a closed box |
      | `bag` | a paper bag |

      ## Facts

      **Records:**
        - **Name:** wrapping \
          **Type:** string \
          **Values:** `§ Wrappings` \
          **Means:** what the customer asked the order be packed in
      ```

  - **Fixture:** bakery-order-wrapped-in-a-crate \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose two guards test the wrapping, a Basic Table of the wrappings, a box and a bag, each key in backticks, and a Facts section declaring the wrapping, its Values the table's citation; one guard tests for a crate, which the table does not hold \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to boxed or bagged.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | boxed | packed in a box | false | true |
      | bagged | packed in a bag | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Guard |
      |---|---|---|---|
      | placed | boxed | the baker packs it | wrapping = "box" |
      | placed | bagged | the baker packs it | wrapping = "crate" |

      ## Wrappings

      **Reference Key:** Wrapping \
      **Required:** Meaning

      | Wrapping | Meaning |
      |---|---|
      | `box` | a closed box |
      | `bag` | a paper bag |

      ## Facts

      **Records:**
        - **Name:** wrapping \
          **Type:** string \
          **Values:** `§ Wrappings` \
          **Means:** what the customer asked the order be packed in
      ```

  - **Fixture:** bakery-order-guards-on-a-fact-nothing-declares \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose two transitions from placed on one trigger, on lines 18 and 19, are guarded by loaves of 5 or more and loaves under 5, with no Facts section and no Reads field \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to boxed or bagged.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | boxed | packed in a box | false | true |
      | bagged | packed in a bag | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Guard |
      |---|---|---|---|
      | placed | boxed | the baker packs it | loaves >= 5 |
      | placed | bagged | the baker packs it | loaves < 5 |
      ```
