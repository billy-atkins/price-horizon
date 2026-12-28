## Test Fixtures

**Records:**
  - **Fixture:** ignore \
    **Holds:** an ignore file naming one folder, `ignored/` \
    **Snippet:**

      ```text
      ignored/
      ```

  - **Fixture:** folders \
    **Holds:** a Folders section listing the root and its `app/` folder, both of Python \
    **Snippet:**

      ```markdown
      ## Folders

      - `./` Python
        - `app/` Python
      ```

  - **Fixture:** folders-of-other \
    **Holds:** a Folders section listing the root and its `other/` folder, both of Python \
    **Snippet:**

      ```markdown
      ## Folders

      - `./` Python
        - `other/` Python
      ```

  - **Fixture:** brief \
    **Holds:** a survey brief of a project named Store, its one part in `app/`, with a local environment and no shared services \
    **Snippet:**

      ```markdown
      # Store

      ## Parts

      Store in `app/`.

      ## What the parts rely on

      No shared services.

      ## Environments

      Local.

      ## Project structure

      One project under `./`.

      ## Slices

      Shared, then store.

      ## Left Open

      None open.

      ## Left out

      None ruled out.
      ```

  - **Fixture:** brief-with-parts-unheaded \
    **Holds:** a survey brief of a project named Store whose word Parts stands as a paragraph \
    **Snippet:**

      ```markdown
      # Store

      Parts

      Store in `app/`.

      ## What the parts rely on

      No shared services.

      ## Environments

      Local.

      ## Project structure

      One project under `./`.

      ## Slices

      Shared, then store.

      ## Left Open

      None open.

      ## Left out

      None ruled out.
      ```

  - **Fixture:** brief-with-parts-twice \
    **Holds:** a survey brief of a project named Store with the heading Parts twice, text under each \
    **Snippet:**

      ```markdown
      # Store

      ## Parts

      One application.

      ## Parts

      Store in `app/`.

      ## What the parts rely on

      No shared services.

      ## Environments

      Local.

      ## Project structure

      One project under `./`.

      ## Slices

      Shared, then store.

      ## Left Open

      None open.

      ## Left out

      None ruled out.
      ```

  - **Fixture:** brief-with-a-section-added \
    **Holds:** a survey brief of a project named Store opening with a section named Extra \
    **Snippet:**

      ```markdown
      # Store

      ## Extra

      One application.

      ## Parts

      Store in `app/`.

      ## What the parts rely on

      No shared services.

      ## Environments

      Local.

      ## Project structure

      One project under `./`.

      ## Slices

      Shared, then store.

      ## Left Open

      None open.

      ## Left out

      None ruled out.
      ```

  - **Fixture:** brief-with-a-heading-renamed \
    **Holds:** a survey brief of a project named Store whose first and fifth sections are both named Slices \
    **Snippet:**

      ```markdown
      # Store

      ## Slices

      Store in `app/`.

      ## What the parts rely on

      No shared services.

      ## Environments

      Local.

      ## Project structure

      One project under `./`.

      ## Slices

      Shared, then store.

      ## Left Open

      None open.

      ## Left out

      None ruled out.
      ```

  - **Fixture:** brief-with-a-field-unfilled \
    **Holds:** a survey brief of a project named Store whose section Slices holds its template's placeholder \
    **Snippet:**

      ```markdown
      # Store

      ## Parts

      Store in `app/`.

      ## What the parts rely on

      No shared services.

      ## Environments

      Local.

      ## Project structure

      One project under `./`.

      ## Slices

      {each slice in its order (`.ai/skills/survey-project-for-specs/SKILL.md § The Survey's Brief`)}

      ## Left Open

      None open.

      ## Left out

      None ruled out.
      ```

  - **Fixture:** brief-with-an-empty-section \
    **Holds:** a survey brief of a project named Store with nothing under Left Open \
    **Snippet:**

      ```markdown
      # Store

      ## Parts

      Store in `app/`.

      ## What the parts rely on

      No shared services.

      ## Environments

      Local.

      ## Project structure

      One project under `./`.

      ## Slices

      Shared, then store.

      ## Left Open

      ## Left out

      None ruled out.
      ```

  - **Fixture:** brief-naming-another-folder \
    **Holds:** a survey brief of a project named Store whose one part stands in `other/` \
    **Snippet:**

      ```markdown
      # Store

      ## Parts

      Store in `other/`.

      ## What the parts rely on

      No shared services.

      ## Environments

      Local.

      ## Project structure

      One project under `./`.

      ## Slices

      Shared, then store.

      ## Left Open

      None open.

      ## Left out

      None ruled out.
      ```

  - **Fixture:** layout \
    **Holds:** five file paths: a file named `build.xml` in each of the folders app, lib, ignored and vendor, and `settings.json` in a folder named `{api}` \
    **Snippet:**

      ```text
      app/build.xml
      lib/build.xml
      ignored/build.xml
      vendor/build.xml
      {api}/settings.json
      ```

  - **Fixture:** previous-runs \
    **Holds:** four file names of surveys: runs 2 and 10 of store, run 41 of store-api, and a run of store whose number is the letter x \
    **Snippet:**

      ```text
      survey-store-run-2.md
      survey-store-run-10.md
      survey-store-api-run-41.md
      survey-store-run-x.md
      ```

  - **Fixture:** archived-run \
    **Holds:** the file name of run 12 of the survey of store \
    **Snippet:**

      ```text
      survey-store-run-12.md
      ```

  - **Fixture:** folders-of-code \
    **Holds:** eleven folders of code alone, no two of one shape, the one with the fewest files first by name \
    **Snippet:**

      ```text
      alpha/a.go
      bravo/a.py
      bravo/b.rb
      charlie/a.py
      charlie/b.rs
      delta/a.py
      delta/b.cs
      echo/a.py
      echo/b.js
      foxtrot/a.py
      foxtrot/b.cpp
      golf/a.py
      golf/b.c
      hotel/a.py
      hotel/b.java
      india/a.py
      india/b.kt
      juliet/a.py
      juliet/b.hs
      zulu/a.py
      zulu/b.php
      ```

  - **Fixture:** mixed-map \
    **Holds:** three file paths: a TypeScript and a TSX file of one name in one folder, and a Go file in another \
    **Snippet:**

      ```text
      src/a.ts
      src/a.tsx
      services/main.go
      ```

  - **Fixture:** lead-valid \
    **Holds:** a slice and its lead with a source and matching owner \
    **Snippet:**

      ```markdown
      - **store** covers `app/`.

      | Result or action | Observer | Supporting paths | Responsible slice | Apparent product coverage | Uncertainties |
      |---|---|---|---|---|---|
      | Report ready | Operator | `app/report.py` | store | Unknown | Delivery |
      ```

  - **Fixture:** lead-missing-path \
    **Holds:** a slice and its lead without a supporting path \
    **Snippet:**

      ```markdown
      - **store** covers `app/`.

      | Result or action | Observer | Supporting paths | Responsible slice | Apparent product coverage | Uncertainties |
      |---|---|---|---|---|---|
      | Report ready | Operator |  | store | Unknown | Delivery |
      ```

  - **Fixture:** lead-unknown-slice \
    **Holds:** a slice and its lead assigned to an undeclared slice \
    **Snippet:**

      ```markdown
      - **store** covers `app/`.

      | Result or action | Observer | Supporting paths | Responsible slice | Apparent product coverage | Uncertainties |
      |---|---|---|---|---|---|
      | Report ready | Operator | `app/report.py` | other | Unknown | Delivery |
      ```

  - **Fixture:** lead-missing-slice \
    **Holds:** a slice and its lead without an owner \
    **Snippet:**

      ```markdown
      - **store** covers `app/`.

      | Result or action | Observer | Supporting paths | Responsible slice | Apparent product coverage | Uncertainties |
      |---|---|---|---|---|---|
      | Report ready | Operator | `app/report.py` |  | Unknown | Delivery |
      ```
