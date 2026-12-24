## Test Fixtures

**Records:**
  - **Fixture:** watering-ration \
    **Holds:** a file on a garden's watering: an Algorithm taking the bed's area and the week's rain and giving the water to pour, rounded half up, its one comparison going to an End or on to a step setting the water, which another End follows, and a Facts section declaring the area, the rain and the water \
    **Snippet:**

      ```markdown
      ## Watering Ration

      How much water a garden bed takes in a week, less what the rain gave it.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - bed area
        - rain

      **Output:**
        - water

      **Runs When:** the gardener plans the week's watering \
      **Rounding Mode:** half up

      | Step | Action |
      |---|---|
      | 1 | Set water to 0 |
      | 2 | If rain >= bed area * 25; otherwise, Go to step 4 |
      | 3 | End |
      | 4 | Set water to bed area * 25 - rain |
      | 5 | End |

      ## Facts

      **Records:**
        - **Name:** bed area \
          **Type:** number \
          **Means:** the area of the bed

        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** watering-ration-never-set \
    **Holds:** a file on a garden's watering: an Algorithm whose Output names the water and whose one step before its End sets the rain, and a Facts section declaring the rain and the water \
    **Snippet:**

      ```markdown
      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:** none \
      **Output:**
        - water

      **Runs When:** the gardener plans the week's watering

      | Step | Action |
      |---|---|
      | 1 | Set rain to 0 |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** watering-ration-jumping-past-its-end \
    **Holds:** a file on a garden's watering: an Algorithm of three steps whose comparison goes to step 7, and a Facts section declaring the rain and the water \
    **Snippet:**

      ```markdown
      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - rain

      **Output:**
        - water

      **Runs When:** the gardener plans the week's watering

      | Step | Action |
      |---|---|
      | 1 | Set water to 10 |
      | 2 | If rain > 10, End; otherwise, Go to step 7 |
      | 3 | End |

      ## Facts

      **Records:**
        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** watering-ration-without-an-end \
    **Holds:** a file on a garden's watering: an Algorithm of one step setting the water and no End, and a Facts section declaring the water \
    **Snippet:**

      ```markdown
      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:** none \
      **Output:**
        - water

      **Runs When:** the gardener plans the week's watering

      | Step | Action |
      |---|---|
      | 1 | Set water to 10 |

      ## Facts

      **Records:**
        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** watering-ration-rounded-to-nearest \
    **Holds:** a file on a garden's watering: an Algorithm whose Rounding Mode is nearest, and a Facts section declaring the bed's area and the water \
    **Snippet:**

      ```markdown
      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - bed area

      **Output:**
        - water

      **Runs When:** the gardener plans the week's watering \
      **Rounding Mode:** nearest

      | Step | Action |
      |---|---|
      | 1 | Set water to bed area * 25 |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** bed area \
          **Type:** number \
          **Means:** the area of the bed

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** watering-ration-unset-on-one-path \
    **Holds:** a file on a garden's watering: an Algorithm whose comparison, step 2 on line 15, ends the run on one branch before step 3 sets the water its Output names, and a Facts section declaring the rain and the water \
    **Snippet:**

      ```markdown
      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:** none \
      **Output:**
        - water

      **Runs When:** the gardener plans the week's watering

      | Step | Action |
      |---|---|
      | 1 | Set rain to 10 |
      | 2 | If rain > 20, End; otherwise, continue |
      | 3 | Set water to 20 - rain. End |

      ## Facts

      **Records:**
        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** watering-ration-set-only-within-a-loop \
    **Holds:** a file on a garden's watering: an Algorithm whose loop over the week's showers sets the water its Output names, ending at step 3 on line 18, and a Facts section declaring the showers and the water \
    **Snippet:**

      ```markdown
      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - showers

      **Output:**
        - water

      **Runs When:** the gardener plans the week's watering

      | Step | Action |
      |---|---|
      | 1 | For each shower of showers, in any order: steps 2 to 2 |
      | 2 | Set water to 0 |
      | 3 | End |

      ## Facts

      **Records:**
        - **Name:** showers \
          **Type:** list<number> \
          **Means:** the rain of each shower this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** watering-ration-set-in-one-part \
    **Holds:** a file on a garden's watering: an Algorithm whose one step, on line 14, sets the bed's part of the water its Output names and ends, and a Facts section declaring the water a context of two parts \
    **Snippet:**

      ```markdown
      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:** none \
      **Output:**
        - water

      **Runs When:** the gardener plans the week's watering

      | Step | Action |
      |---|---|
      | 1 | Set water.bed to 10. End |

      ## Facts

      **Records:**
        - **Name:** water \
          **Type:** context<bed: number, border: number> \
          **Means:** the water to pour on the bed and on its border this week
      ```

  - **Fixture:** watering-ration-set-whole-then-in-one-part \
    **Holds:** a file on a garden's watering: an Algorithm setting the water its Output names whole, then the bed's part of it, and a Facts section declaring the water a context of two parts \
    **Snippet:**

      ```markdown
      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:** none \
      **Output:**
        - water

      **Runs When:** the gardener plans the week's watering

      | Step | Action |
      |---|---|
      | 1 | Set water to { bed: 5, border: 2 } |
      | 2 | Set water.bed to 10. End |

      ## Facts

      **Records:**
        - **Name:** water \
          **Type:** context<bed: number, border: number> \
          **Means:** the water to pour on the bed and on its border this week
      ```

  - **Fixture:** watering-ration-rounded-by-a-fact-elsewhere \
    **Holds:** a file on a garden's watering: an Algorithm whose Rounding Mode names the fact ration rounding, which its Inputs cite from `specs/garden/rounding.md`, and a Facts section declaring the rain and the water \
    **Snippet:**

      ```markdown
      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - rain
        - ration rounding: `specs/garden/rounding.md § Facts [Name: ration rounding]`

      **Output:**
        - water

      **Runs When:** the gardener plans the week's watering \
      **Rounding Mode:** ration rounding

      | Step | Action |
      |---|---|
      | 1 | Set water to rain / 3 |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** ration-rounding-by-a-mode \
    **Holds:** a file declaring one fact, ration rounding, whose Values are two rounding modes, half up and half even \
    **Snippet:**

      ```markdown
      ## Facts

      **Records:**
        - **Name:** ration rounding \
          **Type:** string \
          **Values:** "half up", "half even" \
          **Means:** how the garden rounds a ration
      ```

  - **Fixture:** ration-rounding-by-a-color \
    **Holds:** a file declaring one fact, ration rounding, whose Values are two colors, red and blue \
    **Snippet:**

      ```markdown
      ## Facts

      **Records:**
        - **Name:** ration rounding \
          **Type:** string \
          **Values:** "red", "blue" \
          **Means:** how the garden rounds a ration
      ```

  - **Fixture:** ration-run-by-a-beds-algorithm \
    **Holds:** a file on a garden's beds: Bed, a record type whose Care field cites the rule of a nested construct; Beds, one record nesting an Algorithm that runs the Watering Ration; and the Watering Ration, an Algorithm whose Runs When cites that record \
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

            **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
            **Inputs:**
              - rain

            **Output:**
              - water

            **Runs When:** the gardener asks

            | Step | Action |
            |---|---|
            | 1 | Run `§ Watering Ration`, giving water |
            | 2 | End |

      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - rain

      **Output:**
        - water

      **Runs When:** `§ Beds [Bed: north bed]`

      | Step | Action |
      |---|---|
      | 1 | Set water to 25 - rain |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** ration-run-by-an-uncited-beds-algorithm \
    **Holds:** a file on a garden's beds: Bed, a record type whose Care field cites the rule of a nested construct; Beds, one record nesting an Algorithm that runs the Watering Ration; and the Watering Ration, an Algorithm whose Runs When cites the Beds section and no record of it \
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

            **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
            **Inputs:**
              - rain

            **Output:**
              - water

            **Runs When:** the gardener asks

            | Step | Action |
            |---|---|
            | 1 | Run `§ Watering Ration`, giving water |
            | 2 | End |

      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - rain

      **Output:**
        - water

      **Runs When:** `§ Beds`

      | Step | Action |
      |---|---|
      | 1 | Set water to 25 - rain |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** ration-naming-a-bed-that-runs-nothing \
    **Holds:** a file on a garden's beds: Bed, a record type whose Care field cites the rule of a nested construct; Beds, two records, the north bed's Algorithm running the Watering Ration and the south bed's setting the water itself; and the Watering Ration, an Algorithm whose Runs When cites both \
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

            **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
            **Inputs:**
              - rain

            **Output:**
              - water

            **Runs When:** the gardener asks

            | Step | Action |
            |---|---|
            | 1 | Run `§ Watering Ration`, giving water |
            | 2 | End |

        - **Bed:** south bed \
          **Care:** watered as told

            **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
            **Inputs:**
              - rain

            **Output:**
              - water

            **Runs When:** the gardener asks

            | Step | Action |
            |---|---|
            | 1 | Set water to rain |
            | 2 | End |

      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - rain

      **Output:**
        - water

      **Runs When:** `§ Beds [Bed: north bed]` and `§ Beds [Bed: south bed]`

      | Step | Action |
      |---|---|
      | 1 | Set water to 25 - rain |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** beds-algorithm-run-each-way \
    **Holds:** a file on a garden's beds: Bed, a record type whose Care field cites the rule of a nested construct; Beds, one record nesting an Algorithm; and what cites that record as what it runs, an Algorithm's run, a State Machine's effect and a DAG's work, beside a Constraint whose rule holds after it \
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

            **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
            **Inputs:**
              - rain

            **Output:**
              - water

            **Runs When:** `§ Morning Watering`, `§ Bed Season` and `§ Garden Round`

            | Step | Action |
            |---|---|
            | 1 | Set water to 25 - rain |
            | 2 | End |

      ## Morning Watering

      The watering a gardener does each morning.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - rain

      **Output:**
        - water

      **Runs When:** the gardener asks

      | Step | Action |
      |---|---|
      | 1 | Run `§ Beds [Bed: north bed]`, giving water |
      | 2 | End |

      ## Bed Season

      A bed's season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | sown | it waits for water | true | false |
      | watered | it grows | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Effect |
      |---|---|---|---|
      | sown | watered | the gardener comes | `§ Beds [Bed: north bed]` |

      ## Garden Round

      The round of the garden.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
      **Runs When:** the evening comes

      | Task | Work | Depends On |
      |---|---|---|
      | water the bed | `§ Beds [Bed: north bed]` | none |

      ## Watering Rules

      What holds of the water a bed takes.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint`

      | Constraint | Applies To | Enforced By |
      |---|---|---|
      | water = 25 - rain | after `§ Beds [Bed: north bed]` | `§ Morning Watering [Step: 1]` |

      ## Facts

      **Records:**
        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** morning-watering-running-a-step \
    **Holds:** a file on a garden's watering: an Algorithm whose run cites one step of the Watering Ration, and the Watering Ration, an Algorithm run at the gardener's asking \
    **Snippet:**

      ```markdown
      ## Morning Watering

      The watering a gardener does each morning.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - rain

      **Output:**
        - water

      **Runs When:** the gardener asks

      | Step | Action |
      |---|---|
      | 1 | Run `§ Watering Ration [Step: 1]`, giving water |
      | 2 | End |

      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - rain

      **Output:**
        - water

      **Runs When:** the gardener asks

      | Step | Action |
      |---|---|
      | 1 | Set water to 25 - rain |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** ration-run-when-a-step-comes \
    **Holds:** a file on a garden's watering: an Algorithm running the Watering Ration, and the Watering Ration, an Algorithm whose Runs When cites the step running it and not the Algorithm holding the step \
    **Snippet:**

      ```markdown
      ## Morning Watering

      The watering a gardener does each morning.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - rain

      **Output:**
        - water

      **Runs When:** the gardener asks

      | Step | Action |
      |---|---|
      | 1 | Run `§ Watering Ration`, giving water |
      | 2 | End |

      ## Watering Ration

      How much water a garden bed takes in a week.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - rain

      **Output:**
        - water

      **Runs When:** `§ Morning Watering [Step: 1]`

      | Step | Action |
      |---|---|
      | 1 | Set water to 25 - rain |
      | 2 | End |

      ## Facts

      **Records:**
        - **Name:** rain \
          **Type:** number \
          **Means:** the rain the bed took this week

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** watering-by-a-table-of-rain-and-dew \
    **Holds:** a file on a garden's watering: an Algorithm whose Inputs cite the fact rain and dew from another file and whose step runs the Bed Water table, and that table, whose Reads cites the same fact and whose computed outcome names it \
    **Snippet:**

      ```markdown
      ## Morning Watering

      The watering a gardener does each morning.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - soil
        - rain and dew: `specs/garden/weather.md § Facts [Name: rain and dew]`

      **Output:**
        - water

      **Runs When:** the gardener asks

      | Step | Action |
      |---|---|
      | 1 | Run `§ Bed Water`, giving water |
      | 2 | End |

      ## Bed Water

      The water a bed takes by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Reads:**
        - rain and dew: `specs/garden/weather.md § Facts [Name: rain and dew]`

      **Conditions:** soil \
      **Computed:** water

      | soil | water |
      |---|---|
      | "clay" | 20 - rain and dew |
      | "sand" | 30 - rain and dew |

      ## Facts

      **Records:**
        - **Name:** soil \
          **Type:** string \
          **Values:** "clay", "sand" \
          **Means:** the bed's soil

        - **Name:** water \
          **Type:** number \
          **Means:** the water to pour on the bed this week
      ```

  - **Fixture:** weather-of-rain-and-dew \
    **Holds:** a file declaring one fact, rain and dew, a name holding the word `and` \
    **Snippet:**

      ```markdown
      ## Facts

      **Records:**
        - **Name:** rain and dew \
          **Type:** number \
          **Means:** the water the bed took from the sky this week
      ```
