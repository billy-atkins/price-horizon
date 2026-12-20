## Test Fixtures

**Records:**
  - **Fixture:** heron-spec-with-the-ibis \
    **Holds:** a Markdown file titled Target File with one section, Target, of a sentence about a heron in the reeds and a sentence saying the ibis came with the second commit \
    **Snippet:**

      ```markdown
      # Target File

      ## Target

      The heron stands in the reeds.

      The ibis came with the second commit.
      ```

  - **Fixture:** heron-spec-with-the-ibis-and-the-egret \
    **Holds:** a Markdown file titled Target File with one section, Target, of a sentence about a heron in the reeds, a sentence saying the ibis came with the second commit, and a sentence saying the egret is not yet committed \
    **Snippet:**

      ```markdown
      # Target File

      ## Target

      The heron stands in the reeds.

      The ibis came with the second commit.

      The egret is not yet committed.
      ```

  - **Fixture:** stack-naming-the-code-root-src \
    **Holds:** a technical stack whose table names Python with the one code root `src` and excludes nothing \
    **Snippet:**

      ```markdown
      # Stack

      ## The Stack

      | Language | Code Roots | Excluded |
      |---|---|---|
      | Python | `src` | |
      ```

  - **Fixture:** bittern-spec-with-the-crane \
    **Holds:** a Markdown file titled Inner with one section, Target, of a sentence about a bittern and a sentence about a crane \
    **Snippet:**

      ```markdown
      # Inner

      ## Target

      The bittern is committed in a folder of the repository.

      The crane is not.
      ```

  - **Fixture:** herons-text-with-the-avocet \
    **Holds:** a Markdown file titled Herons whose one section holds a sentence about a heron in the reeds at the edge of the water, a sentence about a heron that cites `specs/target.md § Target`, a sentence about a spoonbill, and a sentence about an avocet that no commit holds \
    **Snippet:**

      ```markdown
      # Herons

      ## Herons

      The heron stands in the reeds at the edge of the water and waits for a fish to pass.

      A heron waits in the reeds for a fish, as `specs/target.md § Target` has one stand.

      The spoonbill sweeps its bill through the water of the fixture alone.

      The avocet came to the fixture after the last commit, and no commit holds it.
      ```

  - **Fixture:** marsh-spec-citing-the-target \
    **Holds:** a Markdown file titled Marsh with one section, Wading, of one sentence about a marsh that cites `specs/target.md § Target` and names no bird \
    **Snippet:**

      ```markdown
      # Marsh

      ## Wading

      The marsh is cited as `specs/target.md § Target` from a spec of its own.
      ```

  - **Fixture:** spoiled-git-object \
    **Holds:** one line of words that are no object git can read, the bytes of a file of a repository's objects \
    **Snippet:**

      ```text
      no object git can read
      ```
