## Test Fixtures

**Records:**
  - **Fixture:** watering-need \
    **Holds:** a file titled Watering of one section, Watering Need, opening with a sentence and declaring a Decision Table by the citation of its definition, with a Conditions field naming soil and season, an Input Values list beneath its key giving soil "clay" and "sand" and season "summer" and "winter", and a table headed soil, season and water of four rows, one for each soil in each season \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Input Values:**
        - soil: "clay", "sand"
        - season: "summer", "winter"

      | soil | season | water |
      |---|---|---|
      | clay | summer | light |
      | clay | winter | little |
      | sand | summer | heavy |
      | sand | winter | light |
      ```

  - **Fixture:** watering-need-two-rows-for-clay-in-summer \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table with no Hit Policy field, a Conditions field naming soil and season, and an Input Values list giving soil "clay" and "sand" and season "summer" and "winter", whose table's second row, on line 16, tests clay in "summer", "winter" beside a first row testing clay in summer \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Input Values:**
        - soil: "clay", "sand"
        - season: "summer", "winter"

      | soil | season | water |
      |---|---|---|
      | clay | summer | light |
      | clay | "summer", "winter" | little |
      | sand | summer | heavy |
      | sand | winter | light |
      ```

  - **Fixture:** watering-need-without-sand-in-winter \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table with a Conditions field naming soil and season and an Input Values list giving soil "clay" and "sand" and season "summer" and "winter", whose table, headed on line 13, holds three rows: clay in summer, clay in winter and sand in summer \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Input Values:**
        - soil: "clay", "sand"
        - season: "summer", "winter"

      | soil | season | water |
      |---|---|---|
      | clay | summer | light |
      | clay | winter | little |
      | sand | summer | heavy |
      ```

  - **Fixture:** watering-need-hit-policy-highest \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table whose Hit Policy field, on line 8, holds Highest, before a Conditions field naming soil and season, an Input Values list giving soil "clay" and "sand" and season "summer" and "winter", and a table of four rows, one for each soil in each season \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Hit Policy:** Highest \
      **Conditions:** soil, season \
      **Input Values:**
        - soil: "clay", "sand"
        - season: "summer", "winter"

      | soil | season | water |
      |---|---|---|
      | clay | summer | light |
      | clay | winter | little |
      | sand | summer | heavy |
      | sand | winter | light |
      ```

  - **Fixture:** watering-need-a-loam-row \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table with a Conditions field naming soil and season and an Input Values list giving soil "clay" and "sand" and season "summer" and "winter", whose table's last row, on line 18, tests loam in winter \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Input Values:**
        - soil: "clay", "sand"
        - season: "summer", "winter"

      | soil | season | water |
      |---|---|---|
      | clay | summer | light |
      | clay | winter | little |
      | sand | summer | heavy |
      | loam | winter | light |
      ```

  - **Fixture:** watering-need-reads-rainfall-bare \
    **Holds:** a file titled Watering of one section, Watering Need, declaring, on line 7, a Decision Table whose Reads list beneath its key holds one item, rainfall, with no colon and no citation, then a Conditions field naming soil and season, an Input Values list giving soil "clay" and "sand" and season "summer" and "winter", and a table of four rows, one for each soil in each season \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Reads:**
        - rainfall

      **Conditions:** soil, season \
      **Input Values:**
        - soil: "clay", "sand"
        - season: "summer", "winter"

      | soil | season | water |
      |---|---|---|
      | clay | summer | light |
      | clay | winter | little |
      | sand | summer | heavy |
      | sand | winter | light |
      ```

  - **Fixture:** watering-by-questions \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table with a Conditions field naming two questions, dry soil? and summer?, and a table headed dry soil?, summer? and water of four rows, one for each pair of true and false \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by whether its soil is dry and whether it is summer.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** dry soil?, summer?

      | dry soil? | summer? | water |
      |---|---|---|
      | true | true | heavy |
      | true | false | light |
      | false | true | light |
      | false | false | little |
      ```

  - **Fixture:** watering-need-input-values-on-the-key-line \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table with a Conditions field naming soil and, on line 9, an Input Values field whose one item, soil "clay" and "sand", stands on its key's line, and a table headed soil and water of two rows, clay and sand \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil \
      **Input Values:** soil: "clay", "sand"

      | soil | water |
      |---|---|
      | clay | light |
      | sand | heavy |
      ```

  - **Fixture:** watering-need-default-output-one-item \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table with a Conditions field naming soil, an Input Values list giving soil "clay", "sand" and "loam", a Default Output field on line 12 with one item beneath its key, water: light, and a table headed soil and water of two rows, clay and sand \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil \
      **Input Values:**
        - soil: "clay", "sand", "loam"

      **Default Output:**
        - water: light

      | soil | water |
      |---|---|
      | clay | little |
      | sand | heavy |
      ```

  - **Fixture:** watering-need-default-output-on-the-key-line \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table with a Conditions field naming soil, an Input Values list giving soil "clay", "sand" and "loam", a Default Output field holding light on its key's line, and a table headed soil and water of two rows, clay and sand \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil \
      **Input Values:**
        - soil: "clay", "sand", "loam"

      **Default Output:** light

      | soil | water |
      |---|---|
      | clay | little |
      | sand | heavy |
      ```

  - **Fixture:** blank-lines-leaving-a-heading-above-a-paragraph \
    **Holds:** a file titled Markdown of one section, Blank Lines, declaring a Decision Table of where a blank line falls with the four conditions the layout check works out, Input Values giving "a heading" and "a paragraph" for the element above and the element below, and two rows, a paragraph above anything and a heading above a heading, so a heading above a paragraph is a case no row decides and no Default Output takes \
    **Snippet:**

      ```markdown
      # Markdown

      ## Blank Lines

      Where a blank line falls.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** The element above, The element below, Ends a list item?, Nested beneath the field above? \
      **Input Values:**
        - The element above: "a heading", "a paragraph"
        - The element below: "a heading", "a paragraph"

      | The element above | The element below | Ends a list item? | Nested beneath the field above? | A blank line between? |
      |---|---|---|---|---|
      | "a paragraph" | - | - | - | true |
      | "a heading" | "a heading" | false | false | true |
      ```

  - **Fixture:** garden-tasks-collected-with-a-why \
    **Holds:** a file titled Garden Tasks of one section, Bed Tasks, declaring a Collect Decision Table of the tasks a bed is given by its soil and the season, its Order any, its Why, on its line after the Input Values, stating that a bed takes each task its soil and its season call for, and three rows: clay aerated, winter mulched and sand in summer watered deeply \
    **Snippet:**

      ```markdown
      # Garden Tasks

      ## Bed Tasks

      The tasks a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Order:** any \
      **Hit Policy:** Collect \
      **Conditions:** soil, season \
      **Input Values:**
        - soil: "clay", "sand"
        - season: "summer", "winter"

      **Why:** A bed takes each task its soil calls for and each its season calls for, so a clay bed in winter is both aerated and mulched, where one row could give it only one.

      | soil | season | task |
      |---|---|---|
      | clay | - | aerate |
      | - | winter | mulch |
      | sand | summer | water deeply |
      ```

  - **Fixture:** garden-tasks-collected-without-a-why \
    **Holds:** a file titled Garden Tasks of one section, Bed Tasks, declaring on line 7 a Collect Decision Table of the tasks a bed is given by its soil and the season, its Order any, holding no Why field, and three rows: clay aerated, winter mulched and sand in summer watered deeply \
    **Snippet:**

      ```markdown
      # Garden Tasks

      ## Bed Tasks

      The tasks a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Order:** any \
      **Hit Policy:** Collect \
      **Conditions:** soil, season \
      **Input Values:**
        - soil: "clay", "sand"
        - season: "summer", "winter"

      | soil | season | task |
      |---|---|---|
      | clay | - | aerate |
      | - | winter | mulch |
      | sand | summer | water deeply |
      ```

  - **Fixture:** watering-unique \
    **Holds:** a Unique watering table with no default, whose two rows give any soil but clay light water in winter and heavy water in summer, so no row matches clay \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Unique

      | soil | season | water |
      |---|---|---|
      | not("clay") | winter | light |
      | not("clay") | summer | heavy |
      ```

  - **Fixture:** watering-default \
    **Holds:** a Unique watering table with a default for uncovered inputs \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Unique \
      **Default Output:** little

      | soil | season | water |
      |---|---|---|
      | not("clay") | winter | light |
      | not("clay") | summer | heavy |
      ```

  - **Fixture:** shared-task \
    **Holds:** an Any table whose overlapping rules give the same task \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      The tasks a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Any

      | soil | season | task |
      |---|---|---|
      | clay | - | aerate |
      | - | winter | aerate |
      ```

  - **Fixture:** watering-priority \
    **Holds:** overlapping summer rules whose first match gives little water and whose higher-priority match gives light water for clay \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Priority \
      **Output Values:** water: "heavy", "light", "little"

      | soil | season | water |
      |---|---|---|
      | sand | - | heavy |
      | - | - | little |
      | - | summer | light |
      ```

  - **Fixture:** watering-first \
    **Holds:** a garden decision table using First, whose three rows all match sand in summer, giving heavy water, then light, then little \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** First

      | soil | season | water |
      |---|---|---|
      | sand | - | heavy |
      | - | summer | light |
      | - | - | little |
      ```

  - **Fixture:** watering-rule-order \
    **Holds:** a garden decision table using Rule order, whose three rows all match sand in summer, giving heavy water, then light, then little \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Rule order

      | soil | season | water |
      |---|---|---|
      | sand | - | heavy |
      | - | summer | light |
      | - | - | little |
      ```

  - **Fixture:** watering-output-order \
    **Holds:** a garden decision table using Output order, whose three rows all match sand in summer, giving heavy water, then light, then little, and whose Output Values rank the three the other way round \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      How much water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Output order \
      **Output Values:** water: "little", "light", "heavy"

      | soil | season | water |
      |---|---|---|
      | sand | - | heavy |
      | - | summer | light |
      | - | - | little |
      ```

  - **Fixture:** bed-tasks \
    **Holds:** a garden decision table using Collect, whose two rows give a clay bed aerate in any season and any bed mulch in winter, so both match clay in winter and neither matches sand in summer \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      The tasks a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Collect \
      **Order:** any

      | soil | season | task |
      |---|---|---|
      | clay | - | aerate |
      | - | winter | mulch |
      ```

  - **Fixture:** conflicting-tasks \
    **Holds:** an Any table whose overlapping rules give different tasks \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      The tasks a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Any

      | soil | season | task |
      |---|---|---|
      | clay | - | aerate |
      | - | winter | mulch |
      ```

  - **Fixture:** frost-tasks \
    **Holds:** a garden decision table using Unique, whose two rows give cover where there is frost and water where there is none \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      The task a garden bed is given, by whether there is frost.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** frost? \
      **Hit Policy:** Unique

      | frost? | task |
      |---|---|
      | true | cover |
      | false | water |
      ```

  - **Fixture:** rainfall-shortfall \
    **Holds:** a garden decision table using Unique, whose two rows test the rainfall against the weekly need, giving the shortfall below it and none otherwise \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      The water a garden bed is given, by the week's rainfall.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** rainfall \
      **Hit Policy:** Unique

      | rainfall | water |
      |---|---|
      | < weekly need | the shortfall |
      | >= weekly need | none |
      ```

  - **Fixture:** litres-sum \
    **Holds:** a garden decision table using Collect sum, whose two rows, clay in any season giving 2 litres and any soil in winter giving 3, both match clay in winter \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      The litres of water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Collect sum

      | soil | season | litres |
      |---|---|---|
      | clay | - | 2 |
      | - | winter | 3 |
      ```

  - **Fixture:** litres-count \
    **Holds:** a garden decision table using Collect count, whose two rows, clay in any season giving 2 litres and any soil in winter giving 3, both match clay in winter \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      The litres of water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Collect count

      | soil | season | litres |
      |---|---|---|
      | clay | - | 2 |
      | - | winter | 3 |
      ```

  - **Fixture:** litres-min \
    **Holds:** a garden decision table using Collect min, whose two rows, clay in any season giving 2 litres and any soil in winter giving 3, both match clay in winter \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      The litres of water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Collect min

      | soil | season | litres |
      |---|---|---|
      | clay | - | 2 |
      | - | winter | 3 |
      ```

  - **Fixture:** litres-max \
    **Holds:** a garden decision table using Collect max, whose two rows, clay in any season giving 2 litres and any soil in winter giving 3, both match clay in winter \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      The litres of water a garden bed is given, by its soil and the season.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil, season \
      **Hit Policy:** Collect max

      | soil | season | litres |
      |---|---|---|
      | clay | - | 2 |
      | - | winter | 3 |
      ```

  - **Fixture:** watering-need-default-output-in-no-form \
    **Holds:** a file of one section, Watering Need, declaring a Decision Table of the water a bed needs by its soil, whose Default Output is an `@` value whose string is the word often \
    **Snippet:**

      ```markdown
      ## Watering Need

      How much water a bed needs, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil \
      **Input Values:**
        - soil: "clay", "sand", "loam"

      **Default Output:** @"often"

      | soil | water |
      |---|---|
      | clay | light |
      | sand | heavy |
      ```

  - **Fixture:** watering-need-default-output-none \
    **Holds:** a file of one section, Watering Need, declaring a Decision Table of the water a bed needs by its soil, whose Default Output is none, whose Input Values give clay, sand and loam and whose two rows match clay and sand \
    **Snippet:**

      ```markdown
      ## Watering Need

      How much water a bed needs, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil \
      **Input Values:**
        - soil: "clay", "sand", "loam"

      **Default Output:** none

      | soil | water |
      |---|---|
      | clay | light |
      | sand | heavy |
      ```

  - **Fixture:** watering-need-no-default-and-no-values \
    **Holds:** a file of one section, Watering Need, declaring a Decision Table of the water a bed needs by its soil, whose Default Output is none and which gives no Input Values \
    **Snippet:**

      ```markdown
      ## Watering Need

      How much water a bed needs, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil \
      **Default Output:** none

      | soil | water |
      |---|---|
      | clay | light |
      | sand | heavy |
      ```

  - **Fixture:** watering-ranked-by-two-columns \
    **Holds:** a file of one section, Bed Care, declaring a Priority Decision Table with two outcome columns, water then shade, whose Output Values rank shade first and then water, and whose two rows both match a frosty bed, the first with the higher ranked water and the second with the higher ranked shade \
    **Snippet:**

      ```markdown
      ## Bed Care

      The water and the shade a bed is given.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Order:** any \
      **Hit Policy:** Priority \
      **Conditions:** frost? \
      **Output Values:**
        - shade: "much", "little"
        - water: "heavy", "light"

      **Why:** a frosty bed takes the heavier watering of the two its rows give

      | frost? | water | shade |
      |---|---|---|
      | true | heavy | little |
      | - | light | much |
      ```

  - **Fixture:** rainfall-against-need \
    **Holds:** a garden decision table using First that tests the rainfall for the weekly need, then for not being less than it, then for not lying between 1 and it, and last tests nothing \
    **Snippet:**

      ```markdown
      ## Garden Decisions

      How a garden bed stands, by the week's rainfall.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Hit Policy:** First \
      **Conditions:** rainfall

      | rainfall | bed |
      |---|---|
      | = weekly need | met |
      | not(< weekly need) | soaked |
      | not([1..weekly need]) | dry |
      | - | unknown |
      ```

  - **Fixture:** rainfall-in-one-expression \
    **Holds:** a file of one section, Rainfall Reading, declaring a Decision Table whose first cell is one expression joining two negations by `and`, and whose second is a list of two tests \
    **Snippet:**

      ```markdown
      ## Rainfall Reading

      What a week's rainfall tells the gardener.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** rainfall

      | rainfall | reading |
      |---|---|
      | not(? < 5) and not(? > 20) | enough |
      | < 5, > 20 | odd |
      ```

  - **Fixture:** watering-need-two-negations \
    **Holds:** a file on a garden's watering: a Decision Table on the bed's soil whose first row's cell holds two tests, each a `not(…)`, and a Facts section declaring the soil and its three values \
    **Snippet:**

      ```markdown
      ## Watering Need

      How a bed is watered, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil

      | soil | water |
      |---|---|
      | not("clay"), not("loam") | heavy |
      | "clay" | light |

      ## Facts

      **Records:**
        - **Name:** soil \
          **Type:** string \
          **Values:** "clay", "loam", "sand" \
          **Means:** the bed's soil
      ```

  - **Fixture:** watering-need-negation-beside-a-test \
    **Holds:** a file on a garden's watering: a Decision Table on the bed's soil whose first row's cell holds a `not(…)` and then a quoted soil, and a Facts section declaring the soil and its three values \
    **Snippet:**

      ```markdown
      ## Watering Need

      How a bed is watered, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil

      | soil | water |
      |---|---|
      | not("clay"), "loam" | heavy |
      | "clay" | light |

      ## Facts

      **Records:**
        - **Name:** soil \
          **Type:** string \
          **Values:** "clay", "loam", "sand" \
          **Means:** the bed's soil
      ```

  - **Fixture:** watering-need-a-number-against-words \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table with a Conditions field naming soil and an Input Values list giving soil every word but "clay", whose first row, on line 14, tests the number 5 and whose second row, on line 15, tests sand \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil \
      **Input Values:**
        - soil: not("clay")

      | soil | water |
      |---|---|
      | 5 | light |
      | sand | heavy |
      ```

  - **Fixture:** watering-by-a-depth-other-than-five \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table with a Conditions field naming depth, whose one row tests any depth but the number 5 \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by its depth.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** depth

      | depth | water |
      |---|---|
      | not(5) | light |
      ```

  - **Fixture:** watering-by-an-instant-with-no-offset \
    **Holds:** a file titled Watering of one section, Watering Need, declaring a Decision Table with a Conditions field naming planted, whose two rows, on lines 13 and 14, test a date and time before nine and before ten of one morning, each written with no offset, so both take an hour before nine \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Need

      How much water a garden bed is given, by when it was planted.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** planted \
      **Default Output:** little

      | planted | water |
      |---|---|
      | < date and time("2024-07-01T09:00:00") | light |
      | < date and time("2024-07-01T10:00:00") | heavy |
      ```
