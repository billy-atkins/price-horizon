## Test Fixtures

**Records:**
  - **Fixture:** bread-order-baked-in-one-batch \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose state baking is governed by the file's second machine, an oven batch with one terminal state, and is left by one transition with no trigger and no guard \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | baking | in the oven, governed by `§ Oven Batch` | false | false |
      | ready | baked and waiting on the shelf | false | false |
      | collected | taken home by the customer | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | placed | baking | the baker loads the oven |
      | baking | ready | none |
      | ready | collected | the customer collects it |

      ## Oven Batch

      One batch of loaves in the oven, from loaded to baked.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | loaded | the loaves in the hot oven | true | false |
      | baked | the loaves done | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | loaded | baked | the oven timer rings |
      ```

  - **Fixture:** bread-order-baked-in-a-batch-of-two-ends \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose state baking is governed by the file's second machine, an oven batch with two terminal states, baked and burnt, and is left by one transition with no trigger and no guard \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | baking | in the oven, governed by `§ Oven Batch` | false | false |
      | ready | baked and waiting on the shelf | false | false |
      | collected | taken home by the customer | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | placed | baking | the baker loads the oven |
      | baking | ready | none |
      | ready | collected | the customer collects it |

      ## Oven Batch

      One batch of loaves in the oven, from loaded to baked or burnt.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | loaded | the loaves in the hot oven | true | false |
      | baked | the loaves done | false | true |
      | burnt | the loaves left in too long | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | loaded | baked | the oven timer rings |
      | loaded | burnt | the oven timer is missed |
      ```

  - **Fixture:** bread-order-governed-by-its-facts \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose state baking's description says governed by and cites the file's Facts section, which declares the oven's heat \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | baking | in the oven, governed by `§ Facts` | false | false |
      | ready | baked and waiting on the shelf | false | false |
      | collected | taken home by the customer | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | placed | baking | the baker loads the oven |
      | baking | ready | none |
      | ready | collected | the customer collects it |

      ## Facts

      **Records:**
        - **Name:** oven heat \
          **Type:** number \
          **Means:** how hot the oven is
      ```

  - **Fixture:** bread-order-protocol-baked-in-one-batch \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order, declared a protocol, whose state baking is governed by the file's second machine, an oven batch with one terminal state, and is left by one transition with no trigger and no guard \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Protocol:** true \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | baking | in the oven, governed by `§ Oven Batch` | false | false |
      | collected | taken home by the customer | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | placed | baking | the baker loads the oven |
      | baking | collected | none |

      ## Oven Batch

      One batch of loaves in the oven, from loaded to baked.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | loaded | the loaves in the hot oven | true | false |
      | baked | the loaves done | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | loaded | baked | the oven timer rings |
      ```

  - **Fixture:** bread-order-baked-in-a-batch-extending-another \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose state baking is governed by the file's third machine, a rye batch extending the second, an oven batch with one terminal state, and is left by one transition with no trigger and no guard. The rye batch adds one state that is not terminal \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | baking | in the oven, governed by `§ Rye Batch` | false | false |
      | ready | baked and waiting on the shelf | false | false |
      | collected | taken home by the customer | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | placed | baking | the baker loads the oven |
      | baking | ready | none |
      | ready | collected | the customer collects it |

      ## Oven Batch

      One batch of loaves in the oven, from loaded to baked.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | loaded | the loaves in the hot oven | true | false |
      | baked | the loaves done | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | loaded | baked | the oven timer rings |

      ## Rye Batch

      One batch of rye loaves, an oven batch with a state of its own.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Extends:** `§ Oven Batch` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | steaming | the oven filled with steam | false | false |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | loaded | steaming | the baker opens the steam |
      ```

  - **Fixture:** bread-order-baked-in-an-extending-batch-with-an-end-of-its-own \
    **Holds:** a file on a bakery's bread orders: a State Machine of an order whose state baking is governed by the file's third machine, a rye batch extending the second, an oven batch with one terminal state, and is left by one transition with no trigger and no guard. The rye batch adds one terminal state, burnt \
    **Snippet:**

      ```markdown
      ## Bread Order

      An order for bread placed at a bakery, from placed to collected.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | placed | ordered, not yet baked | true | false |
      | baking | in the oven, governed by `§ Rye Batch` | false | false |
      | ready | baked and waiting on the shelf | false | false |
      | collected | taken home by the customer | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | placed | baking | the baker loads the oven |
      | baking | ready | none |
      | ready | collected | the customer collects it |

      ## Oven Batch

      One batch of loaves in the oven, from loaded to baked.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | loaded | the loaves in the hot oven | true | false |
      | baked | the loaves done | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | loaded | baked | the oven timer rings |

      ## Rye Batch

      One batch of rye loaves, an oven batch with a state of its own.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Extends:** `§ Oven Batch` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | burnt | the loaves left in too long | false | true |

      **Table Name:** Transitions

      | From | To | Trigger |
      |---|---|---|
      | loaded | burnt | the oven timer is missed |
      ```
