## Test Fixtures

**Records:**
  - **Fixture:** index-of-the-loaf-card \
    **Holds:** an index of a bakery's specifications, a title and a table of two rows naming the files `loaf-card.md` and `loaf-card-form-template.md` \
    **Snippet:**

      ```markdown
      # The Bakery's Specifications

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `loaf-card.md` | The form of the day's loaf card |
      | `loaf-card-form-template.md` | A loaf card to copy and fill |
      ```

  - **Fixture:** loaf-card-form \
    **Holds:** a spec on a bakery's loaf card of two sections: Loaf Card, holding a table of three parts under a Part column, with no Reference Key, whose Heading cells give `# Loaf Card`, `## Loaves` and `## Notes` in that order; and Loaf, declaring a record type Loaf, Plural Name Loaves, of the fields Name, Weight and Crust in that order \
    **Snippet:**

      ```markdown
      # The Bakery's Cards

      ## Loaf Card

      | Part | Heading | Holds |
      |---|---|---|
      | Title | `# Loaf Card` | the day the card is for |
      | Loaves | `## Loaves` | each loaf baked that day |
      | Notes | `## Notes` | what the baker noticed |

      ## Loaf

      A loaf on the card is a record of this type:

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
      **Plural Name:** Loaves \
      **Reference Key:** Name

      | Field | Unique | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Name | true | true | | text | the loaf's name |
      | Weight | false | true | | text | what the loaf weighs |
      | Crust | false | false | none | text | how dark its crust is |
      ```

  - **Fixture:** loaf-card-template-in-its-form \
    **Holds:** a template of a loaf card whose first placeholder cites `specs/loaf-card.md § Loaf Card`, laying out the headings `# Loaf Card`, `## Loaves` and `## Notes` in that order, and under Loaves one record of the fields Name, Weight and Crust in that order, each a placeholder citing `specs/loaf-card.md § Loaf` \
    **Snippet:**

      ```markdown
      # Loaf Card

      **Day:** {the day the card is for (`specs/loaf-card.md § Loaf Card`)}

      ## Loaves

      **Records:**
        - **Name:** {the loaf's name (`specs/loaf-card.md § Loaf`)} \
          **Weight:** {what it weighs (`specs/loaf-card.md § Loaf`)} \
          **Crust:** {how dark its crust is (`specs/loaf-card.md § Loaf`)}

      ## Notes

      {what the baker noticed}
      ```

  - **Fixture:** loaf-card-template-citing-no-form \
    **Holds:** a template of a loaf card of a title and one placeholder, on line 3, which cites nothing \
    **Snippet:**

      ```markdown
      # Loaf Card

      **Day:** {the day the card is for}
      ```

  - **Fixture:** loaf-card-template-of-a-rolls-heading \
    **Holds:** a template of a loaf card whose first placeholder cites `specs/loaf-card.md § Loaf Card`, laying out the headings `# Loaf Card`, `## Loaves`, `## Rolls` on line 9, and `## Notes` \
    **Snippet:**

      ```markdown
      # Loaf Card

      **Day:** {the day the card is for (`specs/loaf-card.md § Loaf Card`)}

      ## Loaves

      {each loaf baked that day}

      ## Rolls

      {each roll baked that day}

      ## Notes

      {what the baker noticed}
      ```

  - **Fixture:** loaf-card-template-of-notes-first \
    **Holds:** a template of a loaf card whose first placeholder cites `specs/loaf-card.md § Loaf Card`, laying out the headings `# Loaf Card`, `## Notes`, and `## Loaves` on line 9 \
    **Snippet:**

      ```markdown
      # Loaf Card

      **Day:** {the day the card is for (`specs/loaf-card.md § Loaf Card`)}

      ## Notes

      {what the baker noticed}

      ## Loaves

      {each loaf baked that day}
      ```

  - **Fixture:** loaf-card-template-of-a-shape-field \
    **Holds:** a template of a loaf card whose first placeholder cites `specs/loaf-card.md § Loaf Card`, laying out the headings `# Loaf Card`, `## Loaves` and `## Notes`, and under Loaves one record of the fields Name, Weight and, on line 10, Shape, each a placeholder citing `specs/loaf-card.md § Loaf` \
    **Snippet:**

      ```markdown
      # Loaf Card

      **Day:** {the day the card is for (`specs/loaf-card.md § Loaf Card`)}

      ## Loaves

      **Records:**
        - **Name:** {the loaf's name (`specs/loaf-card.md § Loaf`)} \
          **Weight:** {what it weighs (`specs/loaf-card.md § Loaf`)} \
          **Shape:** {how it is shaped (`specs/loaf-card.md § Loaf`)}

      ## Notes

      {what the baker noticed}
      ```

  - **Fixture:** loaf-card-template-of-crust-before-weight \
    **Holds:** a template of a loaf card whose first placeholder cites `specs/loaf-card.md § Loaf Card`, laying out the headings `# Loaf Card`, `## Loaves` and `## Notes`, and under Loaves one record of the fields Name, Crust and, on line 10, Weight, each a placeholder citing `specs/loaf-card.md § Loaf` \
    **Snippet:**

      ```markdown
      # Loaf Card

      **Day:** {the day the card is for (`specs/loaf-card.md § Loaf Card`)}

      ## Loaves

      **Records:**
        - **Name:** {the loaf's name (`specs/loaf-card.md § Loaf`)} \
          **Crust:** {how dark its crust is (`specs/loaf-card.md § Loaf`)} \
          **Weight:** {what it weighs (`specs/loaf-card.md § Loaf`)}

      ## Notes

      {what the baker noticed}
      ```

  - **Fixture:** loaf-card-form-under-a-table-of-ovens \
    **Holds:** a spec on a bakery's loaf card whose section Loaf Card holds a table of ovens, then a table of two parts whose Reference Key is Part, whose columns are Heading, Holds and Part in that order, its Heading cells `# Loaf Card` and `## Loaves`, and one Holds cell holding an escaped pipe \
    **Snippet:**

      ```markdown
      # The Bakery's Cards

      ## Loaf Card

      | Oven | Heat |
      |---|---|
      | East | high |

      **Reference Key:** Part

      | Heading | Holds | Part |
      |---|---|---|
      | `# Loaf Card` | the day the card is for | Title |
      | `## Loaves` | each loaf \| roll baked | Loaves |
      ```

  - **Fixture:** loaf-card-template-citing-the-bread-skill \
    **Holds:** a template of a loaf card of the heading `# Loaf Card` and one placeholder, which cites a skill's section, `.ai/skills/bake-bread/SKILL.md § Loaf Card` \
    **Snippet:**

      ```markdown
      # Loaf Card

      **Day:** {the day the card is for (`.ai/skills/bake-bread/SKILL.md § Loaf Card`)}
      ```

  - **Fixture:** loaf-card-template-of-notes-citing-the-bread-skill \
    **Holds:** a template of a loaf card whose first placeholder cites a skill's section, `.ai/skills/bake-bread/SKILL.md § Loaf Card`, laying out the heading `# Loaf Card` and, on line 5, `## Notes` \
    **Snippet:**

      ```markdown
      # Loaf Card

      **Day:** {the day the card is for (`.ai/skills/bake-bread/SKILL.md § Loaf Card`)}

      ## Notes

      {what the baker noticed}
      ```

  - **Fixture:** oven-log-form-keyed-by-form \
    **Holds:** a spec on a bakery's oven log: its words name the title and two level-three headings, and its table of parts, keyed by Part, gives in its Form cells the fields Day and Baker, then the sections Loads and Cleaning \
    **Snippet:**

      ```markdown
      # The Bakery's Logs

      ## Oven Log

      A log opens with a level-one heading, `Oven Log`. Its section Loads holds the level-three headings Morning and Evening.

      **Reference Key:** Part \
      **Required:** Form, Holds

      | Part | Form | Holds |
      |---|---|---|
      | Day | a `**Day:**` field | the day the log is for |
      | Baker | a `**Baker:**` field | who tended the oven |
      | Loads | a `## Loads` section | each load baked |
      | Cleaning | a `## Cleaning` section | when the oven was swept |
      ```

  - **Fixture:** oven-log-template \
    **Holds:** a template of an oven log citing `specs/loaf-card.md § Oven Log`: its title, the fields Day and Baker, the section Loads with the headings Morning and Evening beneath it, and the section Cleaning \
    **Snippet:**

      ```markdown
      # Oven Log

      **Day:** {the day the log is for (`specs/loaf-card.md § Oven Log`)} \
      **Baker:** {who tended the oven (`specs/loaf-card.md § Oven Log`)}

      ## Loads

      ### Morning

      {each load baked before noon}

      ### Evening

      {each load baked after noon}

      ## Cleaning

      {when the oven was swept}
      ```

  - **Fixture:** oven-log-template-of-an-odor \
    **Holds:** a template of an oven log citing `specs/loaf-card.md § Oven Log`: its title, the fields Day and, on line 4, Odor, the section Loads with the headings Morning, Evening and, on line 16, Crumbs beneath it, and the section Cleaning \
    **Snippet:**

      ```markdown
      # Oven Log

      **Day:** {the day the log is for (`specs/loaf-card.md § Oven Log`)} \
      **Odor:** {how the oven smelled (`specs/loaf-card.md § Oven Log`)}

      ## Loads

      ### Morning

      {each load baked before noon}

      ### Evening

      {each load baked after noon}

      ### Crumbs

      {what fell from the loaves}

      ## Cleaning

      {when the oven was swept}
      ```

  - **Fixture:** oven-log-form-keyed-by-section \
    **Holds:** a spec on a bakery's oven log: its words give the title, and its table of parts, keyed by Section, names the sections Loads and Cleaning \
    **Snippet:**

      ```markdown
      # The Bakery's Logs

      ## Oven Log

      A log is titled `Oven Log`. Each section this section's table names has a `##` heading, in the table's order:

      **Reference Key:** Section \
      **Required:** Holds

      | Section | Holds |
      |---|---|
      | Loads | each load baked |
      | Cleaning | when the oven was swept |
      ```

  - **Fixture:** oven-log-template-of-sections \
    **Holds:** a template of an oven log citing `specs/loaf-card.md § Oven Log`: its title, a paragraph, and the sections Loads and Cleaning in that order \
    **Snippet:**

      ```markdown
      # Oven Log

      {the day, in a paragraph (`specs/loaf-card.md § Oven Log`)}

      ## Loads

      {each load baked}

      ## Cleaning

      {when the oven was swept}
      ```

  - **Fixture:** oven-log-template-of-sections-reversed \
    **Holds:** a template of an oven log citing `specs/loaf-card.md § Oven Log`: its title, a paragraph, the section Cleaning and, on line 9, the section Loads \
    **Snippet:**

      ```markdown
      # Oven Log

      {the day, in a paragraph (`specs/loaf-card.md § Oven Log`)}

      ## Cleaning

      {when the oven was swept}

      ## Loads

      {each load baked}
      ```

  - **Fixture:** oven-log-form-keyed-by-field \
    **Holds:** a spec on a bakery's oven log whose table of parts, keyed by Field, names the fields Baker and Day \
    **Snippet:**

      ```markdown
      # The Bakery's Logs

      ## Oven Log

      A log is titled `Oven Log`, and holds the fields this section's table names:

      **Reference Key:** Field \
      **Required:** Description

      | Field | Description |
      |---|---|
      | Baker | who tended the oven |
      | Day | the day the log is for |
      ```

  - **Fixture:** oven-log-template-of-fields \
    **Holds:** a template of an oven log citing `specs/loaf-card.md § Oven Log`: its title and the fields Baker and Day in that order \
    **Snippet:**

      ```markdown
      # Oven Log

      **Baker:** {who tended the oven (`specs/loaf-card.md § Oven Log`)} \
      **Day:** {the day the log is for (`specs/loaf-card.md § Oven Log`)}
      ```

  - **Fixture:** oven-log-template-of-fields-reversed \
    **Holds:** a template of an oven log citing `specs/loaf-card.md § Oven Log`: its title, the field Day and, on line 4, the field Baker \
    **Snippet:**

      ```markdown
      # Oven Log

      **Day:** {the day the log is for (`specs/loaf-card.md § Oven Log`)} \
      **Baker:** {who tended the oven (`specs/loaf-card.md § Oven Log`)}
      ```

  - **Fixture:** oven-log-form-without-its-table \
    **Holds:** a spec on a bakery's oven log whose section holds one table, of ovens and their heat, and no table of a log's parts \
    **Snippet:**

      ```markdown
      # The Bakery's Logs

      ## Oven Log

      A log is titled `Oven Log`.

      **Reference Key:** Oven \
      **Required:** Heat

      | Oven | Heat |
      |---|---|
      | East | high |
      ```

  - **Fixture:** oven-log-template-of-no-table \
    **Holds:** a template of an oven log of a title and one placeholder, on line 3, which cites `specs/loaf-card.md § Oven Log` \
    **Snippet:**

      ```markdown
      # Oven Log

      {the day, in a paragraph (`specs/loaf-card.md § Oven Log`)}
      ```
