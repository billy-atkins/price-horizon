## Test Fixtures

**Records:**
  - **Fixture:** ignore \
    **Holds:** one folder ignored by the project \
    **Snippet:**

      ```text
      ignored/
      ```

  - **Fixture:** folders \
    **Holds:** a root and its application folder \
    **Snippet:**

      ```markdown
      ## Folders

      - `./` Python
        - `app/` Python
      ```

  - **Fixture:** brief \
    **Holds:** one application with a local environment and no shared services \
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

  - **Fixture:** layout \
    **Holds:** siblings sharing a build file name, an ignored tree, an exclusion and a distinct folder with literal braces \
    **Snippet:**

      ```text
      app/build.xml
      lib/build.xml
      ignored/build.xml
      vendor/build.xml
      {api}/settings.json
      ```

  - **Fixture:** previous-runs \
    **Holds:** two numbered store runs beside another project and a nonnumeric suffix \
    **Snippet:**

      ```text
      survey-store-run-2.md
      survey-store-run-10.md
      survey-store-api-run-41.md
      survey-store-run-x.md
      ```

  - **Fixture:** mixed-map \
    **Holds:** two variants and a third path for a survey with a display limit of two \
    **Snippet:**

      ```text
      src/a.ts
      src/a.tsx
      services/main.go
      ```
