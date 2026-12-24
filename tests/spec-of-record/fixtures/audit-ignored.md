## Test Fixtures

**Records:**
  - **Fixture:** bakery-working-files \
    **Holds:** a Markdown file titled Working Files whose section Kinds of Working File holds a table of two rows naming the folder `.bakery/drafts/` and the file `.bakery/oven-log.md` \
    **Snippet:**

      ```markdown
      # Working Files

      ## Kinds of Working File

      | File | Holds |
      |---|---|
      | `.bakery/drafts/` | recipes being tried |
      | `.bakery/oven-log.md` | each bake's temperatures |
      ```

  - **Fixture:** bakery-working-files-untabled \
    **Holds:** a Markdown file titled Working Files whose section Kinds of Working File holds one sentence and no table \
    **Snippet:**

      ```markdown
      # Working Files

      ## Kinds of Working File

      The bakery keeps its drafts apart.
      ```

  - **Fixture:** ignore-the-bakery-folder \
    **Holds:** an ignore file of a comment line and one line naming the folder `.bakery/` \
    **Snippet:**

      ```gitignore
      # what the bakery keeps out of version control
      .bakery/
      ```

  - **Fixture:** ignore-the-drafts-alone \
    **Holds:** an ignore file of one line naming the folder `.bakery/drafts/` \
    **Snippet:**

      ```gitignore
      .bakery/drafts/
      ```

  - **Fixture:** ignore-the-bakery-folder-but-its-log \
    **Holds:** an ignore file of a line naming the folder `.bakery/` and a line opening with `!` naming `.bakery/oven-log.md` \
    **Snippet:**

      ```gitignore
      .bakery/
      !.bakery/oven-log.md
      ```

  - **Fixture:** ignore-the-log-as-a-folder \
    **Holds:** an ignore file of a line naming the folder `.bakery/drafts/` and a line naming `.bakery/oven-log.md/`, ending in a slash \
    **Snippet:**

      ```gitignore
      .bakery/drafts/
      .bakery/oven-log.md/
      ```

  - **Fixture:** open-the-log \
    **Holds:** an ignore file matching the contents of the bakery folder with an exception for its log \
    **Snippet:**

      ```gitignore
      .bakery/*
      !.bakery/oven-log.md
      ```

  - **Fixture:** exclude-the-log-again \
    **Holds:** an ignore file matching the contents of the bakery folder with an exception for its log and a later exclusion of that log \
    **Snippet:**

      ```gitignore
      .bakery/*
      !.bakery/oven-log.md
      .bakery/oven-log.md
      ```

  - **Fixture:** bakery-working-files-under-a-table-of-ovens \
    **Holds:** a Markdown file titled Working Files whose section Kinds of Working File holds a table of ovens, then a table whose Reference Key is File, its File column written last, of two rows naming the folder `.bakery/drafts/` and the file `.bakery/oven-log.md`, the first row holding an escaped pipe \
    **Snippet:**

      ```markdown
      # Working Files

      ## Kinds of Working File

      | Oven | Heat |
      |---|---|
      | East | high |

      **Reference Key:** File

      | Holds | File |
      |---|---|
      | recipes for a loaf \| a roll | `.bakery/drafts/` |
      | each bake's temperatures | `.bakery/oven-log.md` |
      ```

  - **Fixture:** bakery-working-files-naming-no-path \
    **Holds:** a Markdown file titled Working Files whose section Kinds of Working File holds a table of one row, its File cell the words the drafts \
    **Snippet:**

      ```markdown
      # Working Files

      ## Kinds of Working File

      | File | Holds |
      |---|---|
      | the drafts | recipes being tried |
      ```

  - **Fixture:** ignore-the-log-after-a-blank-line \
    **Holds:** an ignore file of a comment line, a blank line and a line naming the file `.bakery/oven-log.md` \
    **Snippet:**

      ```gitignore
      # what the bakery keeps out of version control

      .bakery/oven-log.md
      ```
