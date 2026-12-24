## Test Fixtures

**Records:**
  - **Fixture:** registry-of-a-bread-skill \
    **Holds:** a registry of skills titled Registered Skills, a section Skill Registrations of one record registering the skill `bake-bread` \
    **Snippet:**

      ```markdown
      ## Registered Skills

      ### Skill Registrations

      **Records:**
        - **Skill:** bake-bread \
          **The Rules It Serves:**
            - Bakes a loaf
      ```

  - **Fixture:** bread-skill-in-its-form \
    **Holds:** a skill file opening with front matter whose name is `bake-bread` and whose description is two sentences, then a title and a Workflow section of one step \
    **Snippet:**

      ```markdown
      ---
      name: bake-bread
      description: Bake a loaf of bread. Use when the bakery needs a loaf.
      ---

      # Bake Bread

      ## Workflow

      **Knead the dough.** Knead it for ten minutes.
      ```

  - **Fixture:** bread-skill-named-otherwise \
    **Holds:** a skill file opening with front matter whose name is `bake-cake` and whose description is two sentences, then a title and a Workflow section of one step \
    **Snippet:**

      ```markdown
      ---
      name: bake-cake
      description: Bake a loaf of bread. Use when the bakery needs a loaf.
      ---

      # Bake Bread

      ## Workflow

      **Knead the dough.** Knead it for ten minutes.
      ```

  - **Fixture:** bread-skill-undescribed \
    **Holds:** a skill file opening with front matter whose name is `bake-bread` and which holds no description, then a title and a Workflow section of one step \
    **Snippet:**

      ```markdown
      ---
      name: bake-bread
      ---

      # Bake Bread

      ## Workflow

      **Knead the dough.** Knead it for ten minutes.
      ```

  - **Fixture:** bread-skill-without-a-workflow \
    **Holds:** a skill file opening with front matter whose name is `bake-bread` and whose description is two sentences, then a title and a section titled Steps of one step \
    **Snippet:**

      ```markdown
      ---
      name: bake-bread
      description: Bake a loaf of bread. Use when the bakery needs a loaf.
      ---

      # Bake Bread

      ## Steps

      **Knead the dough.** Knead it for ten minutes.
      ```

  - **Fixture:** bread-skill-without-front-matter \
    **Holds:** a skill file of a title and a Workflow section of one step, with no front matter \
    **Snippet:**

      ```markdown
      # Bake Bread

      ## Workflow

      **Knead the dough.** Knead it for ten minutes.
      ```

  - **Fixture:** bread-script \
    **Holds:** a Python script of one function printing that the loaf is baked \
    **Snippet:**

      ```python
      def main():
          print("the loaf is baked")
      ```

  - **Fixture:** bread-skill-of-a-long-description \
    **Holds:** a skill file opening with front matter whose name is `bake-bread` and whose description is one line of more than 1,024 characters, then a title and a Workflow section of one step \
    **Snippet:**

      ```markdown
      ---
      name: bake-bread
      description: Bake a loaf of bread. Use when the bakery needs a loaf for the shop. Use when the bakery needs a loaf for the inn. Use when the bakery needs a loaf for the school. Use when the bakery needs a loaf for the harbor master. Use when the bakery needs a loaf for the lighthouse. Use when the bakery needs a loaf for the ferry crew. Use when the bakery needs a loaf for the market stall. Use when the bakery needs a loaf for the fishing boats. Use when the bakery needs a loaf for the chapel supper. Use when the bakery needs a loaf for the town hall. Use when the bakery needs a loaf for the library reading. Use when the bakery needs a loaf for the railway kitchen. Use when the bakery needs a loaf for the summer fair. Use when the bakery needs a loaf for the winter fair. Use when the bakery needs a loaf for the rowing club. Use when the bakery needs a loaf for the garden party. Use when the bakery needs a loaf for the farm hands. Use when the bakery needs a loaf for the night watch. Use when the bakery needs a loaf for the morning post. Use when the bakery needs a loaf for the baker's own table.
      ---

      # Bake Bread

      ## Workflow

      **Knead the dough.** Knead it for ten minutes.
      ```

  - **Fixture:** registry-of-a-bread-skill-of-a-long-name \
    **Holds:** a registry of skills titled Registered Skills, a section Skill Registrations of one record registering a skill whose name, `bake-a-loaf-of-bread-for-the-whole-harbor-town-on-each-market-morning`, is longer than 64 characters \
    **Snippet:**

      ```markdown
      ## Registered Skills

      ### Skill Registrations

      **Records:**
        - **Skill:** bake-a-loaf-of-bread-for-the-whole-harbor-town-on-each-market-morning \
          **The Rules It Serves:**
            - Bakes a loaf
      ```

  - **Fixture:** bread-skill-of-a-long-name \
    **Holds:** a skill file opening with front matter whose name, `bake-a-loaf-of-bread-for-the-whole-harbor-town-on-each-market-morning`, is longer than 64 characters and whose description is two sentences, then a title and a Workflow section of one step \
    **Snippet:**

      ```markdown
      ---
      name: bake-a-loaf-of-bread-for-the-whole-harbor-town-on-each-market-morning
      description: Bake a loaf of bread. Use when the bakery needs a loaf.
      ---

      # Bake Bread

      ## Workflow

      **Knead the dough.** Knead it for ten minutes.
      ```

  - **Fixture:** skill-fields-giving-no-limit-of-a-description \
    **Holds:** a file on writing a skill whose section Authoring a Skill holds a table keyed by Field with a Most Characters column and two rows, `name`, its cell a number, and `description`, its cell empty \
    **Snippet:**

      ```markdown
      ## Authoring a Skill

      **Reference Key:** Field \
      **Required:** Holds

      | Field | Holds | Most Characters |
      |---|---|---|
      | `name` | the name of the skill's directory | 64 |
      | `description` | when the skill should run | |
      ```

  - **Fixture:** bread-skill-holding-a-card-form \
    **Holds:** a skill file opening with front matter whose name is `bake-bread` and whose description is two sentences, then a title, a Workflow section of one step and a section Loaf Card holding a table of one part under a Part column, with no Reference Key, whose Heading cell gives `# Loaf Card` \
    **Snippet:**

      ```markdown
      ---
      name: bake-bread
      description: Bake a loaf of bread. Use when the bakery needs a loaf.
      ---

      # Bake Bread

      ## Workflow

      **Write the card.** Fill the day's loaf card.

      ## Loaf Card

      | Part | Heading | Holds |
      |---|---|---|
      | Title | `# Loaf Card` | the day the card is for |
      ```
