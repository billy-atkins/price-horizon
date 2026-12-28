## Test Fixtures

**Records:**
  - **Fixture:** guide-ferry-retitled-beside-a-harbor \
    **Holds:** a guide to an island whose section on the ferry is titled The Ferry and Its Times, naming the north quay, followed by a section The Harbor saying it was dredged \
    **Snippet:**

      ```markdown
      # The Island Guide

      ## The Ferry and Its Times

      The ferry leaves from the north quay.

      ## The Harbor

      The harbor was dredged last spring.
      ```

  - **Fixture:** guide-giving-the-first-ferry \
    **Holds:** a guide to an island, its section The Ferry naming the north quay and its section The Lighthouse the keeper at dusk, ending in a line giving the hour the first ferry leaves \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the north quay.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk.

      The first ferry leaves at seven.
      ```

  - **Fixture:** guide-giving-the-first-ferry-from-the-south-quay \
    **Holds:** the guide giving the hour the first ferry leaves, its ferry leaving from the south quay and its lighthouse keeper trimming the lamp at dusk \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the south quay.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dusk.

      The first ferry leaves at seven.
      ```

  - **Fixture:** guide-giving-the-first-ferry-from-the-south-quay-its-keeper-at-dawn \
    **Holds:** the guide giving the hour the first ferry leaves, its ferry leaving from the south quay and its lighthouse keeper trimming the lamp at dawn \
    **Snippet:**

      ```markdown
      # The Island Guide

      A visitor reaches the island by water.

      ## The Ferry

      The ferry leaves from the south quay.

      ## The Lighthouse

      The lighthouse stands at the western point, and its keeper trims the lamp at dawn.

      The first ferry leaves at seven.
      ```

  - **Fixture:** guide-holding-the-hours-table \
    **Holds:** a guide to an island whose section The Ferry holds a Decision Table of the ferry's hours by season, giving no Hit Policy, a row for winter and a row for every other season \
    **Snippet:**

      ```markdown
      # The Island Guide

      ## The Ferry

      The ferry leaves from the north quay.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** Season

      | Season | The ferry |
      |---|---|
      | "winter" | runs twice a day |
      | not("winter") | runs each hour |
      ```

  - **Fixture:** guide-holding-a-table-of-no-hit-policy-given \
    **Holds:** a guide to an island whose section The Ferry holds a Decision Table of the ferry's hours by season, its Hit Policy Whenever \
    **Snippet:**

      ```markdown
      # The Island Guide

      ## The Ferry

      The ferry leaves from the north quay.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Hit Policy:** Whenever \
      **Conditions:** Season

      | Season | The ferry |
      |---|---|
      | "winter" | runs twice a day |
      | - | runs each hour |
      ```

  - **Fixture:** birds-spec-repeating-the-heron \
    **Holds:** a spec titled Birds in two sections, The Heron and The Egret, its egret's sentence replaced by the heron's sentence again and a sentence saying a crane flies over \
    **Snippet:**

      ```markdown
      # Birds

      ## The Heron

      The heron stands in the reeds at dusk and waits.

      ## The Egret

      The heron stands in the reeds at dusk and waits.

      A crane flies over.
      ```

  - **Fixture:** birds-spec-carrying-links-and-a-crane \
    **Holds:** a spec titled Birds in two sections, each sentence citing the other section of specs/birds.md by a citation carrying its link, the egret wading at first light, ending in a sentence saying a crane flies over \
    **Snippet:**

      ```markdown
      # Birds

      ## The Heron

      The heron stands in the reeds at dusk, where [`specs/birds.md § The Egret`](/specs/birds.md#the-egret) has its neighbour wade.

      ## The Egret

      The egret wades the shallows at first light, far from the reeds of [`specs/birds.md § The Heron`](/specs/birds.md#the-heron).

      A crane flies over.
      ```

  - **Fixture:** birds-spec-carrying-links-its-egret-at-dusk \
    **Holds:** a spec titled Birds in two sections, each sentence citing the other section of specs/birds.md by a citation carrying its link, the egret wading at dusk, ending in a sentence saying a crane flies over \
    **Snippet:**

      ```markdown
      # Birds

      ## The Heron

      The heron stands in the reeds at dusk, where [`specs/birds.md § The Egret`](/specs/birds.md#the-egret) has its neighbour wade.

      ## The Egret

      The egret wades the shallows at dusk, far from the reeds of [`specs/birds.md § The Heron`](/specs/birds.md#the-heron).

      A crane flies over.
      ```

  - **Fixture:** notes-citing-the-ferry-by-its-link \
    **Holds:** a page of notes whose one sentence cites the section The Ferry of docs/guide.md, the citation carrying its link \
    **Snippet:**

      ```markdown
      # Notes

      The ferry's quay is named in [`docs/guide.md § The Ferry`](/docs/guide.md#the-ferry).
      ```

  - **Fixture:** guide-holding-crossings-collected-with-a-why \
    **Holds:** a guide to an island whose section The Ferry holds a Collect Decision Table of the ferry's crossings by season, its Order any, stating its Why \
    **Snippet:**

      ```markdown
      # The Island Guide

      ## The Ferry

      The ferry leaves from the north quay.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Order:** any \
      **Hit Policy:** Collect \
      **Conditions:** Season \
      **Input Values:**
        - Season: "summer", "winter"

      **Why:** A summer day takes the morning and the evening crossing together, where one row could give it only one.

      | Season | The ferry crosses |
      |---|---|
      | - | in the morning |
      | "summer" | in the evening |
      ```

  - **Fixture:** guide-holding-crossings-collected-without-a-why \
    **Holds:** a guide to an island whose section The Ferry holds a Collect Decision Table of the ferry's crossings by season, its Order any, stating no Why \
    **Snippet:**

      ```markdown
      # The Island Guide

      ## The Ferry

      The ferry leaves from the north quay.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Order:** any \
      **Hit Policy:** Collect \
      **Conditions:** Season \
      **Input Values:**
        - Season: "summer", "winter"

      | Season | The ferry crosses |
      |---|---|
      | - | in the morning |
      | "summer" | in the evening |
      ```
