## Test Fixtures

**Records:**
  - **Fixture:** registry-of-one-skill \
    **Holds:** a registry of a bakery's skills, a section Skill Registrations of one record registering the skill `bake-bread` \
    **Snippet:**

      ```markdown
      ## Registered Skills

      ### Skill Registrations

      **Records:**
        - **Skill:** bake-bread \
          **The Rules It Serves:**
            - the bakery's rules on bread
      ```

  - **Fixture:** registry-of-two-skills \
    **Holds:** a registry of a bakery's skills, a section Skill Registrations of two records registering the skills `bake-bread` and `ice-cakes` \
    **Snippet:**

      ```markdown
      ## Registered Skills

      ### Skill Registrations

      **Records:**
        - **Skill:** bake-bread \
          **The Rules It Serves:**
            - the bakery's rules on bread

        - **Skill:** ice-cakes \
          **The Rules It Serves:**
            - the bakery's rules on cakes
      ```

  - **Fixture:** registry-of-no-skill \
    **Holds:** a registry of a bakery's skills, a section Skill Registrations holding no record \
    **Snippet:**

      ```markdown
      ## Registered Skills

      ### Skill Registrations

      **Records:**
      ```

  - **Fixture:** registry-of-a-skill-unnamed \
    **Holds:** a registry of a bakery's skills, a section Skill Registrations of two records, the first naming the skill `bake-bread` and the second, on line 10, naming ice cakes in plain words \
    **Snippet:**

      ```markdown
      ## Registered Skills

      ### Skill Registrations

      **Records:**
        - **Skill:** bake-bread \
          **The Rules It Serves:**
            - the bakery's rules on bread

        - **Skill:** ice cakes \
          **The Rules It Serves:**
            - the bakery's rules on cakes
      ```

  - **Fixture:** registry-of-a-table \
    **Holds:** a registry of a bakery's skills as a commit held it before the registry held records, a section Registered Skills holding a table of two rows naming the skills `bake-bread` and `ice-cakes` in backticks \
    **Snippet:**

      ```markdown
      ## Registered Skills

      | Skill | The Rules It Serves |
      |---|---|
      | `bake-bread` | the bakery's rules on bread |
      | `ice-cakes` | the bakery's rules on cakes |
      ```

  - **Fixture:** bread-skill-file \
    **Holds:** a skill's own file for baking bread, a title and one sentence \
    **Snippet:**

      ```markdown
      # Bake Bread

      Bakes the day's loaves before the shop opens.
      ```

  - **Fixture:** short-script-threshold \
    **Holds:** a script length threshold in the second row of a report table with the key column last \
    **Snippet:**

      ```markdown
      ## Authoring a Skill

      **Reference Key:** Report \
      **Required:** Physical Lines

      | Physical Lines | Report |
      |---|---|
      | 10 | Other |
      | 42 | Long scripts |
      ```

  - **Fixture:** missing-script-threshold \
    **Holds:** a report table where only another report has a threshold \
    **Snippet:**

      ```markdown
      ## Authoring a Skill

      **Reference Key:** Report \
      **Required:** Physical Lines

      | Report | Physical Lines |
      |---|---|
      | Other | 10 |
      ```

  - **Fixture:** two-line-icing-script \
    **Holds:** a Python script at the two-line reporting threshold \
    **Snippet:**

      ```python
      def ice():
          return True
      ```

  - **Fixture:** three-line-bread-script \
    **Holds:** a Python script one line over the reporting threshold \
    **Snippet:**

      ```python
      from bakery import oven

      done = oven.ready()
      ```

  - **Fixture:** four-line-oven-helper \
    **Holds:** a Python helper two lines over the reporting threshold \
    **Snippet:**

      ```python
      def ready():
          temperature = 180
          target = 175
          return temperature >= target
      ```
