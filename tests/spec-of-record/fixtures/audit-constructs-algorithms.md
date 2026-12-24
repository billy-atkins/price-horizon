## Test Fixtures

**Records:**
  - **Fixture:** watering-ration \
    **Holds:** a file on a garden's watering: an Algorithm taking the bed's area and the week's rain and giving the water to pour, rounded half up, its one comparison going to an End or on to a last step, and a Facts section declaring the area, the rain and the water \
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
