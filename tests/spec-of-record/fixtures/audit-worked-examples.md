**Records:**
  - **Fixture:** methodology-index-of-loaves \
    **Holds:** an index of a bakery's methodology, a title and a table of one row naming a file `loaves.md` \
    **Snippet:**

      ```markdown
      # The Bakery's Methodology

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `loaves.md` | How a loaf is made |
      ```

  - **Fixture:** loaves-naming-the-sourdough-examples \
    **Holds:** a methodology file on loaves whose one section names, on line 5, the folder of worked examples `specs/methodology/examples/bread/sourdough/` \
    **Snippet:**

      ```markdown
      # Loaves

      ## Sourdough

      The worked examples of a sourdough loaf stand in `specs/methodology/examples/bread/sourdough/`.
      ```

  - **Fixture:** loaves-naming-sourdough-and-rye-examples \
    **Holds:** a methodology file on loaves whose one section names the folder of worked examples `specs/methodology/examples/bread/sourdough/` on line 5 and the folder `specs/methodology/examples/bread/rye/` on line 7 \
    **Snippet:**

      ```markdown
      # Loaves

      ## Sourdough

      The worked examples of a sourdough loaf stand in `specs/methodology/examples/bread/sourdough/`.

      The worked examples of a rye loaf stand in `specs/methodology/examples/bread/rye/`.
      ```

  - **Fixture:** loaves-naming-a-levain-example \
    **Holds:** a methodology file on loaves whose one section names the folder of worked examples `specs/methodology/examples/bread/sourdough/` on line 5 and the file `specs/methodology/examples/bread/sourdough/levain.md` on line 7 \
    **Snippet:**

      ```markdown
      # Loaves

      ## Sourdough

      The worked examples of a sourdough loaf stand in `specs/methodology/examples/bread/sourdough/`.

      Its levain is worked through in `specs/methodology/examples/bread/sourdough/levain.md`.
      ```

  - **Fixture:** sourdough-starter-example \
    **Holds:** a worked example of feeding a sourdough starter, a title and one sentence \
    **Snippet:**

      ```markdown
      # Feeding a Starter

      The starter takes equal weights of flour and water each morning.
      ```

  - **Fixture:** rye-proving-example \
    **Holds:** a worked example of proving a rye loaf, a title and one sentence \
    **Snippet:**

      ```markdown
      # Proving a Rye Loaf

      A rye loaf proves in a floured basket for two hours.
      ```

  - **Fixture:** starter-fed \
    **Holds:** one introduced and cited case \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `§ Starter § Example of feeding a starter`.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-two-feedings \
    **Holds:** the same citation after adding a sibling \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `§ Starter § Example of feeding a starter`.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.

      ### Example of forgetting the flour

      #### Example Introductions

      **Records:**
        - **Name:** forgetting-the-flour \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** Feed equal weights. \
          **Warning Sign:** The feeding contains only water. \
          **Consequence:** The culture receives no flour.

      #### Specimen

      The baker adds 50 grams of water alone.
      ```

  - **Fixture:** starter-unintroduced-correction \
    **Holds:** two cases with only one introduction \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      ### Example of forgetting the flour

      #### Example Introductions

      **Records:**
        - **Name:** forgetting-the-flour \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** Feed equal weights. \
          **Warning Sign:** The feeding contains only water. \
          **Consequence:** The culture receives no flour.

      #### Specimen

      The baker adds 50 grams of water alone.

      ### Example of feeding a starter

      Mix equal weights.
      ```

  - **Fixture:** starter-late-introduction \
    **Holds:** prose before the introduction \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      ### Example of feeding a starter

      Mix the flour.

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-missing-consequence \
    **Holds:** an issue without its consequence \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      ### Example of forgetting the flour

      #### Example Introductions

      **Records:**
        - **Name:** forgetting-the-flour \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** Feed equal weights. \
          **Warning Sign:** The feeding contains only water.

      #### Specimen

      The baker adds 50 grams of water alone.
      ```

  - **Fixture:** starter-misclassified-warning \
    **Holds:** diagnostic fields on a positive model \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      ### Example of forgetting the flour

      #### Example Introductions

      **Records:**
        - **Name:** forgetting-the-flour \
          **Purpose:** Example to follow \
          **Expected Behavior:** Feed equal weights. \
          **Warning Sign:** The feeding contains only water. \
          **Consequence:** The culture receives no flour.

      #### Specimen

      The baker adds 50 grams of water alone.
      ```

  - **Fixture:** starter-unknown-purpose \
    **Holds:** an unknown purpose \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Feeding \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-missing-expectation \
    **Holds:** a case without its expectation \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-repeated-title \
    **Holds:** two cases carrying the same heading \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** forgetting-the-flour \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** Feed equal weights. \
          **Warning Sign:** The feeding contains only water. \
          **Consequence:** The culture receives no flour.

      #### Specimen

      The baker adds 50 grams of water alone.
      ```

  - **Fixture:** starter-citing-topic \
    **Holds:** a citation ending at the topic \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `§ Starter`.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-citing-file \
    **Holds:** a citation ending at the file \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `specs/methodology/loaves.md`.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-citing-specimen \
    **Holds:** a citation ending at the specimen \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `§ Starter § Example of feeding a starter § Specimen`.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-with-name \
    **Holds:** a standalone starter teaching file eliciting the finding "missing Name" \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `§ Starter § Example of feeding a starter`.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-with-purpose \
    **Holds:** a standalone starter teaching file eliciting the finding "missing Purpose" \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `§ Starter § Example of feeding a starter`.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-with-warning \
    **Holds:** a standalone starter teaching file eliciting the finding "missing Warning Sign" \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `§ Starter § Example of feeding a starter`.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.

      ### Example of forgetting the flour

      #### Example Introductions

      **Records:**
        - **Name:** forgetting-the-flour \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** Feed equal weights. \
          **Consequence:** The culture receives no flour.

      #### Specimen

      The baker adds 50 grams of water alone.
      ```

  - **Fixture:** starter-with-fence-first \
    **Holds:** a standalone starter teaching file eliciting the finding "expected one Example Introductions section first" \
    **Snippet:**

      ~~~markdown
      # Bread

      ## Starter

      See example `§ Starter § Example of feeding a starter`.

      ### Example of feeding a starter

      ```text
      #### Example Introductions
      ```

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ~~~

  - **Fixture:** starter-with-no-heading \
    **Holds:** a standalone starter teaching file eliciting the finding "no dedicated example section" \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      A loaf rises.
      ```

  - **Fixture:** starter-with-file-heading \
    **Holds:** a standalone starter teaching file eliciting the finding "expected a containing topic" \
    **Snippet:**

      ```markdown
      # Bread

      See example `§ Starter § Example of feeding a starter`.

      ## Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-with-two-records \
    **Holds:** a standalone starter teaching file eliciting the finding "expected exactly one introduction record" \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `§ Starter § Example of feeding a starter`.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

        - **Name:** second \
          **Purpose:** Example to follow \
          **Expected Behavior:** Feed the starter.

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.
      ```

  - **Fixture:** starter-unintroduced-first-case \
    **Holds:** a missing first introduction on a page whose second case has its introduction \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `§ Starter § Example of feeding a starter`.

      ### Example of feeding a starter

      #### Specimen

      Mix 50 grams of flour with 50 grams of water.

      ### Example of forgetting the flour

      #### Example Introductions

      **Records:**
        - **Name:** forgetting-the-flour \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** Feed equal weights. \
          **Warning Sign:** The feeding contains only water. \
          **Consequence:** The culture receives no flour.

      #### Specimen

      The baker adds 50 grams of water alone.
      ```

  - **Fixture:** starter-nested-instead-of-specimen \
    **Holds:** an introduced starter case whose only other child is a second case, with that nested case holding the sole specimen \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      See example `§ Starter § Example of feeding a starter`.

      ### Example of feeding a starter

      #### Example Introductions

      **Records:**
        - **Name:** feeding-a-starter \
          **Purpose:** Example to follow \
          **Expected Behavior:** Measure equal weights of water and flour.

      #### Example of forgetting the flour

      ##### Example Introductions

      **Records:**
        - **Name:** forgetting-the-flour \
          **Purpose:** Issue to recognize \
          **Expected Behavior:** Feed equal weights. \
          **Warning Sign:** The feeding contains only water. \
          **Consequence:** The culture receives no flour.

      ##### Specimen

      The baker adds 50 grams of water alone.
      ```
