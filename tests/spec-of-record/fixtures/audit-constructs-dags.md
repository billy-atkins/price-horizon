## Test Fixtures

**Records:**
  - **Fixture:** morning-bake \
    **Holds:** a file on a bakery's morning bake: a DAG of three tasks, a dough mixed by an Algorithm and an oven heated outside the specs, free at once, then the loaves baked by an Algorithm once both are done; the two Algorithms, each run when the DAG runs; and a Facts section declaring the flour, the dough, the oven's heat and the loaves \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bakery's morning bake: the dough mixed and the oven heated, then the loaves baked.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the morning bake, at 04:00 each day the bakery opens

      | Task | Work | Depends On |
      |---|---|---|
      | mix dough | `§ Dough Mix` | none |
      | heat oven | none, leaving oven heat | none |
      | bake loaves | `§ Loaf Bake` | mix dough, heat oven |

      ## Dough Mix

      The dough the morning's flour makes.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - flour

      **Output:**
        - dough

      **Runs When:** `§ Morning Bake`

      | Step | Action |
      |---|---|
      | 1 | Set dough to flour * 1.6 |
      | 2 | End |

      ## Loaf Bake

      The loaves the dough makes in the heated oven.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - dough
        - oven heat

      **Output:**
        - loaves

      **Runs When:** `§ Morning Bake`

      | Step | Action |
      |---|---|
      | 1 | Set loaves to floor(dough / 0.5) |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** flour \
          **Type:** number \
          **Means:** the flour weighed out for the morning

        - **Name:** dough \
          **Type:** number \
          **Means:** the dough mixed from the flour

        - **Name:** oven heat \
          **Type:** number \
          **Means:** how hot the oven is once heated

        - **Name:** loaves \
          **Type:** number \
          **Means:** how many loaves the morning baked
      ```

  - **Fixture:** morning-bake-waiting-on-a-missing-task \
    **Holds:** a file on a bakery's morning bake: a DAG of two tasks done outside the specs, the second depending on a task named proof dough that its table does not hold, and a Facts section declaring the dough and the loaves \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bakery's morning bake: the dough mixed, then the loaves baked.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the morning bake, at 04:00 each day the bakery opens

      | Task | Work | Depends On |
      |---|---|---|
      | mix dough | none, leaving dough | none |
      | bake loaves | none, leaving loaves | proof dough |

      ## Facts

      **Records:**
        - **Name:** dough \
          **Type:** number \
          **Means:** the dough mixed for the morning

        - **Name:** loaves \
          **Type:** number \
          **Means:** how many loaves the morning baked
      ```

  - **Fixture:** morning-bake-in-a-circle \
    **Holds:** a file on a bakery's morning bake: a DAG of two tasks done outside the specs, each depending on the other, and a Facts section declaring the dough and the loaves \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bakery's morning bake: the dough mixed and the loaves baked.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the morning bake, at 04:00 each day the bakery opens

      | Task | Work | Depends On |
      |---|---|---|
      | mix dough | none, leaving dough | bake loaves |
      | bake loaves | none, leaving loaves | mix dough |

      ## Facts

      **Records:**
        - **Name:** dough \
          **Type:** number \
          **Means:** the dough mixed for the morning

        - **Name:** loaves \
          **Type:** number \
          **Means:** how many loaves the morning baked
      ```

  - **Fixture:** morning-bake-two-mixers \
    **Holds:** a file on a bakery's morning bake: a DAG of two tasks free at once, each done outside the specs and each leaving the dough, and a Facts section declaring the dough \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bakery's morning bake: the dough mixed by hand and by machine.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the morning bake, at 04:00 each day the bakery opens

      | Task | Work | Depends On |
      |---|---|---|
      | mix by hand | none, leaving dough | none |
      | mix by machine | none, leaving dough | none |

      ## Facts

      **Records:**
        - **Name:** dough \
          **Type:** number \
          **Means:** the dough mixed for the morning
      ```

  - **Fixture:** morning-bake-task-names \
    **Holds:** a DAG of twelve independent tasks: seven whose names hold a comma, the word and or the ending ended, alone and in each combination, four whose names are and alone, ended alone, and and before or after another word, and one whose name holds none of these \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bakery prepares its first batch.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the bakery opens

      | Task | Work | Depends On |
      |---|---|---|
      | mix, stir | none | none |
      | mix and stir | none | none |
      | bake ended | none | none |
      | mix, stir and bake | none | none |
      | mix, bake ended | none | none |
      | mix and bake ended | none | none |
      | mix, stir and bake ended | none | none |
      | and | none | none |
      | ended | none | none |
      | and bake | none | none |
      | bake and | none | none |
      | hand knead | none | none |
      ```

  - **Fixture:** morning-bake-priced-as-it-is-weighed \
    **Holds:** a file on a bakery's morning bake: a DAG of two tasks free at once, one leaving the flour and one running a Decision Table whose one condition computes the flour doubled, the table, and a Facts section declaring the flour and the batch \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bakery weighs its flour and sizes its batch.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the bakery opens

      | Task | Work | Depends On |
      |---|---|---|
      | weigh flour | none, leaving flour | none |
      | size batch | `§ Batch Size` | none |

      ## Batch Size

      How large a batch the flour makes.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** flour * 2

      | flour * 2 | batch |
      |---|---|
      | < 10 | small |
      | >= 10 | large |

      ## Facts

      **Records:**
        - **Name:** flour \
          **Type:** number \
          **Means:** the flour weighed out for the morning

        - **Name:** batch \
          **Type:** string \
          **Means:** how large the batch is
      ```

  - **Fixture:** bed-care-run-by-a-beds-machine \
    **Holds:** a file on a garden's beds: Bed, a record type whose Care field cites the rule of a nested construct; Beds, one record nesting a State Machine whose state open is worked by the Bed Care; and Bed Care, a DAG whose Runs When cites that record \
    **Snippet:**

      ```markdown
      ## Bed

      A bed of the garden.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Beds \
      **Reference Key:** Bed

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Bed | true | true | | text | the bed's name |
      | Care | false | true | | text | how it is watered, holding a construct as `specs/methodology/modeling-constructs.md § Fields § A Nested Construct` has one nested |

      ## Beds

      **Records:**
        - **Bed:** north bed \
          **Care:** watered as told

            **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
            **Table Name:** States

            | State | Description | Initial | Terminal |
            |---|---|---|---|
            | open | the bed is worked as `§ Bed Care` has it | true | false |
            | closed | the bed rests | false | true |

            **Table Name:** Transitions

            | From | To | Trigger |
            |---|---|---|
            | open | closed | the frost comes |

      ## Bed Care

      The week's care of a bed.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** `§ Beds [Bed: north bed]`

      | Task | Work | Depends On |
      |---|---|---|
      | weed | none | none |
      | rake | none | weed |
      ```

  - **Fixture:** bed-care-run-by-an-uncited-beds-machine \
    **Holds:** a file on a garden's beds: Bed, a record type whose Care field cites the rule of a nested construct; Beds, one record nesting a State Machine whose state open is worked by the Bed Care; and Bed Care, a DAG whose Runs When names an occurrence alone \
    **Snippet:**

      ```markdown
      ## Bed

      A bed of the garden.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Beds \
      **Reference Key:** Bed

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Bed | true | true | | text | the bed's name |
      | Care | false | true | | text | how it is watered, holding a construct as `specs/methodology/modeling-constructs.md § Fields § A Nested Construct` has one nested |

      ## Beds

      **Records:**
        - **Bed:** north bed \
          **Care:** watered as told

            **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
            **Table Name:** States

            | State | Description | Initial | Terminal |
            |---|---|---|---|
            | open | the bed is worked as `§ Bed Care` has it | true | false |
            | closed | the bed rests | false | true |

            **Table Name:** Transitions

            | From | To | Trigger |
            |---|---|---|
            | open | closed | the frost comes |

      ## Bed Care

      The week's care of a bed.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the week opens

      | Task | Work | Depends On |
      |---|---|---|
      | weed | none | none |
      | rake | none | weed |
      ```

  - **Fixture:** flour-weighed-surely \
    **Holds:** a file on a bakery's morning bake: a DAG of two tasks, the flour weighed and then the dough mixed under a guard reading the flour, the weighing unguarded and waited for to be done \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bread baked each morning.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the shop opens

      | Task | Work | Depends On | Guard |
      |---|---|---|---|
      | weigh flour | none, leaving flour | none | none |
      | mix dough | none | weigh flour | flour > 5 |

      ## Facts

      **Records:**
        - **Name:** flour \
          **Type:** number \
          **Means:** the weight of the flour

        - **Name:** rye ordered? \
          **Type:** boolean \
          **Means:** whether a customer ordered rye bread
      ```

  - **Fixture:** flour-topped-up-under-a-guard \
    **Holds:** a file on a bakery's morning bake: a DAG of two tasks, the flour weighed and then the dough mixed under a guard reading the flour, the weighing guarded and done by an Algorithm whose Inputs and Output both name the flour \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bread baked each morning.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the shop opens

      | Task | Work | Depends On | Guard |
      |---|---|---|---|
      | weigh flour | `§ Topping Up` | none | rye ordered? |
      | mix dough | none | weigh flour | flour > 5 |

      ## Topping Up

      How the flour already weighed is topped up.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - flour

      **Output:**
        - flour

      **Runs When:** `§ Morning Bake`

      | Step | Action |
      |---|---|
      | 1 | Set flour to flour + 1 |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** flour \
          **Type:** number \
          **Means:** the weight of the flour

        - **Name:** rye ordered? \
          **Type:** boolean \
          **Means:** whether a customer ordered rye bread
      ```

  - **Fixture:** flour-weighed-under-a-guard \
    **Holds:** a file on a bakery's morning bake: a DAG of two tasks, the flour weighed and then the dough mixed under a guard reading the flour, the weighing guarded \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bread baked each morning.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the shop opens

      | Task | Work | Depends On | Guard |
      |---|---|---|---|
      | weigh flour | none, leaving flour | none | rye ordered? |
      | mix dough | none | weigh flour | flour > 5 |

      ## Facts

      **Records:**
        - **Name:** flour \
          **Type:** number \
          **Means:** the weight of the flour

        - **Name:** rye ordered? \
          **Type:** boolean \
          **Means:** whether a customer ordered rye bread
      ```

  - **Fixture:** flour-weighing-ended \
    **Holds:** a file on a bakery's morning bake: a DAG of two tasks, the flour weighed and then the dough mixed under a guard reading the flour, the weighing under a timeout and waited for to have ended \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bread baked each morning.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the shop opens

      | Task | Work | Depends On | Guard | Timeout |
      |---|---|---|---|---|
      | weigh flour | none, leaving flour | none | none | @"PT5M" |
      | mix dough | none | weigh flour ended | flour > 5 | none |

      ## Facts

      **Records:**
        - **Name:** flour \
          **Type:** number \
          **Means:** the weight of the flour

        - **Name:** rye ordered? \
          **Type:** boolean \
          **Means:** whether a customer ordered rye bread
      ```

  - **Fixture:** flour-weighed-past-a-tolerated-failure \
    **Holds:** a file on a bakery's morning bake: a DAG of two tasks, the flour weighed and then the dough mixed under a guard reading the flour, the weighing done by a nested DAG whose one task is tolerated \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bread baked each morning.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the shop opens

      | Task | Work | Depends On | Guard |
      |---|---|---|---|
      | weigh flour | `§ Weighing` | none | none |
      | mix dough | none | weigh flour | flour > 5 |

      ## Weighing

      The flour weighed, past a scale that fails.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** `§ Morning Bake`

      | Task | Work | Depends On | Timeout | Tolerated |
      |---|---|---|---|---|
      | use scale | none, leaving flour | none | @"PT5M" | true |

      ## Facts

      **Records:**
        - **Name:** flour \
          **Type:** number \
          **Means:** the weight of the flour

        - **Name:** rye ordered? \
          **Type:** boolean \
          **Means:** whether a customer ordered rye bread
      ```

  - **Fixture:** morning-bake-defaulting-as-it-is-weighed \
    **Holds:** a file on a bakery's morning bake: a DAG of two tasks free to start together, one leaving the flour weighed and one running the Batch Size table, and that table, whose Default Output for its computed column names the flour \
    **Snippet:**

      ```markdown
      ## Morning Bake

      The bakery's morning.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the bakery opens

      | Task | Work | Depends On |
      |---|---|---|
      | weigh flour | none, leaving flour | none |
      | size batch | `§ Batch Size` | none |

      ## Batch Size

      How many loaves a batch holds.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** day \
      **Computed:** loaves \
      **Default Output:** flour * 2

      | day | loaves |
      |---|---|
      | "Sunday" | 40 |

      ## Facts

      **Records:**
        - **Name:** day \
          **Type:** string \
          **Means:** the day of the week

        - **Name:** flour \
          **Type:** number \
          **Means:** the flour weighed

        - **Name:** loaves \
          **Type:** number \
          **Means:** the loaves in a batch
      ```
