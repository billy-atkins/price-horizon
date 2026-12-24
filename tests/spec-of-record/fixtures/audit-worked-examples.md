## Test Fixtures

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
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, introduced and holding a Specimen, and a citation of that example \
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
    **Holds:** a file on bread whose section Starter holds two examples, of feeding a starter and of forgetting the flour, each introduced and holding a Specimen, and a citation of the first \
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
    **Holds:** a file on bread whose section Starter holds two examples: of forgetting the flour, introduced as an issue, and of feeding a starter, holding one sentence and no introduction \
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
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, a sentence standing before its introduction \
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
    **Holds:** a file on bread whose section Starter holds one example, of forgetting the flour, introduced as an issue with a Warning Sign and no Consequence \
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
    **Holds:** a file on bread whose section Starter holds one example, of forgetting the flour, introduced as an example to follow with a Warning Sign and a Consequence \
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
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, its introduction giving the Purpose `Feeding` \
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
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, its introduction holding no Expected Behavior \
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
    **Holds:** a file on bread whose section Starter holds two examples under one heading, Example of feeding a starter, the second introduced as forgetting the flour \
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
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, introduced and holding a Specimen, and a citation of the section Starter \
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
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, introduced and holding a Specimen, and a citation of the file `specs/methodology/loaves.md` \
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
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, introduced and holding a Specimen, and a citation of that example's Specimen \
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

  - **Fixture:** starter-introduced-with-no-name \
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, its introduction holding no Name \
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

  - **Fixture:** starter-introduced-with-no-purpose \
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, its introduction holding no Purpose \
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

  - **Fixture:** starter-issue-with-no-warning-sign \
    **Holds:** a file on bread whose section Starter holds two examples, of feeding a starter and of forgetting the flour, the second introduced as an issue with a Consequence and no Warning Sign \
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
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, a fenced block showing the heading Example Introductions standing before its introduction \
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
    **Holds:** a file on bread whose section Starter holds one sentence and no example \
    **Snippet:**

      ```markdown
      # Bread

      ## Starter

      A loaf rises.
      ```

  - **Fixture:** starter-with-file-heading \
    **Holds:** a file on bread holding one example, of feeding a starter, directly under its title \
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
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, its introduction holding two records \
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
    **Holds:** a file on bread whose section Starter holds two examples, of feeding a starter and of forgetting the flour, the first holding no introduction \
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
    **Holds:** a file on bread whose section Starter holds one example, of feeding a starter, introduced and holding no Specimen, and beneath it a second example, of forgetting the flour, introduced and holding one \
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
