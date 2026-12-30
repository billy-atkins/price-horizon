## Test Fixtures

**Records:**
  - **Fixture:** heron-spec \
    **Holds:** a Markdown file titled Target File with one section, Target, of one sentence about a heron in the reeds \
    **Snippet:**

      ```markdown
      # Target File

      ## Target

      The heron stands in the reeds.
      ```

  - **Fixture:** heron-spec-cited-in-its-own-file \
    **Holds:** a Markdown file titled Target File with a section Target of one sentence about a heron, and a section Citing that cites `specs/target.md § Target` \
    **Snippet:**

      ```markdown
      # Target File

      ## Target

      The heron stands in the reeds.

      ## Citing

      The reeds are cited as `specs/target.md § Target`.
      ```

  - **Fixture:** stack-naming-one-code-root \
    **Holds:** a technical stack whose table names Python with the one code root `code` and excludes nothing \
    **Snippet:**

      ```markdown
      # Stack

      ## The Stack

      | Language | Code Roots | Excluded |
      |---|---|---|
      | Python | `code` | |
      ```

  - **Fixture:** stack-naming-a-file-at-the-root \
    **Holds:** a technical stack whose table names Python with two code roots, the directory `code` and the file `Dockerfile` at the project root, and excludes nothing \
    **Snippet:**

      ```markdown
      # Stack

      ## The Stack

      | Language | Code Roots | Excluded |
      |---|---|---|
      | Python | `code`, `Dockerfile` | |
      ```

  - **Fixture:** stack-naming-two-files-at-the-root \
    **Holds:** a technical stack whose table names Python with two code roots, the files `Dockerfile` and `Procfile` at the project root, and excludes nothing \
    **Snippet:**

      ```markdown
      # Stack

      ## The Stack

      | Language | Code Roots | Excluded |
      |---|---|---|
      | Python | `Dockerfile`, `Procfile` | |
      ```

  - **Fixture:** spec-naming-the-file-at-the-root \
    **Holds:** a spec of one section, Image, naming `Dockerfile` and `Makefile` each alone in a code span \
    **Snippet:**

      ```markdown
      # Image File

      ## Image

      The image is built from `Dockerfile` and never by a `Makefile`.
      ```

  - **Fixture:** heron-function \
    **Holds:** a Python function named heron returning a string that holds the word heron \
    **Snippet:**

      ```python
      def heron():
          return 'a heron in code'
      ```

  - **Fixture:** egret-function \
    **Holds:** a Python function named egret returning a string that holds the words egret and heron \
    **Snippet:**

      ```python
      def egret():
          return 'an egret and a heron in other code'
      ```

  - **Fixture:** heron-class \
    **Holds:** a Python class named Heron and a function named heron that constructs it \
    **Snippet:**

      ```python
      class Heron:
          pass


      def heron():
          return Heron()
      ```

  - **Fixture:** heron-test \
    **Holds:** a Python function named heron_test returning a string that holds the word heron \
    **Snippet:**

      ```python
      def heron_test():
          return 'a heron in a test'
      ```

  - **Fixture:** design-citing-the-heron \
    **Holds:** a Markdown file titled Design Document whose one section, The Problem, names a heron and cites `specs/target.md § Target` \
    **Snippet:**

      ```markdown
      # Design Document

      ## The Problem

      The heron is cited as `specs/target.md § Target` from this design.
      ```

  - **Fixture:** plan-citing-the-heron \
    **Holds:** a Markdown file titled Another Plan whose one section, Notes, names a heron and cites `specs/target.md § Target` \
    **Snippet:**

      ```markdown
      # Another Plan

      ## Notes

      A heron in another plan, citing `specs/target.md § Target` too.
      ```

  - **Fixture:** plan-on-a-heron-in-the-reeds \
    **Holds:** a Markdown file titled Another Plan whose one section holds a sentence about a heron in the reeds \
    **Snippet:**

      ```markdown
      # Another Plan

      ## Notes

      The heron stands in the reeds of another plan.
      ```

  - **Fixture:** follow-ups-naming-a-heron \
    **Holds:** a Markdown file titled Follow-ups whose one section names a heron and cites nothing \
    **Snippet:**

      ```markdown
      # Follow-ups

      ## One

      A heron in the follow-ups.
      ```

  - **Fixture:** reeds-spec \
    **Holds:** a Markdown file titled Reeds with a section Herons of two sentences, on a heron waiting in the reeds for a fish and on an egret wading, and a section Cranes of one sentence \
    **Snippet:**

      ```markdown
      # Reeds

      ## Herons

      The heron stands in the reeds at the edge of the water and waits for a fish to pass.

      The egret wades through the shallow water and stirs the mud with one foot.

      ## Cranes

      The crane calls across the marsh at dawn, and the others answer from the far bank.
      ```

  - **Fixture:** herons-text-holding-a-sentence-of-the-reeds \
    **Holds:** a Markdown file titled Herons whose one section holds three sentences: a heron standing in the reeds at the edge of the water and waiting for a fish to pass, a heron waiting in the reeds, citing `specs/target.md § Target`, and a spoonbill sweeping its bill \
    **Snippet:**

      ```markdown
      # Herons

      ## Herons

      The heron stands in the reeds at the edge of the water and waits for a fish to pass.

      A heron waits in the reeds for a fish, as `specs/target.md § Target` has one stand.

      The spoonbill sweeps its bill through the water of the fixture alone.
      ```

  - **Fixture:** bittern-spec \
    **Holds:** a Markdown file titled Inner with one section, Target, of one sentence about a bittern \
    **Snippet:**

      ```markdown
      # Inner

      ## Target

      The bittern is committed in a folder of the repository.
      ```

  - **Fixture:** seven-wading-birds \
    **Holds:** a Markdown file titled Birds of seven sections, each one sentence saying a named wading bird stands in the reeds at dusk and waits for the tide to turn, the sentences alike but for the bird \
    **Snippet:**

      ```markdown
      # Birds

      ## The Heron

      The heron stands in the reeds at dusk and waits for the tide to turn.

      ## The Egret

      The egret stands in the reeds at dusk and waits for the tide to turn.

      ## The Ibis

      The ibis stands in the reeds at dusk and waits for the tide to turn.

      ## The Stork

      The stork stands in the reeds at dusk and waits for the tide to turn.

      ## The Crane

      The crane stands in the reeds at dusk and waits for the tide to turn.

      ## The Bittern

      The bittern stands in the reeds at dusk and waits for the tide to turn.

      ## The Spoonbill

      The spoonbill stands in the reeds at dusk and waits for the tide to turn.
      ```

  - **Fixture:** head-git-cannot-read \
    **Holds:** one line of words that are no reference git reads as a repository's HEAD \
    **Snippet:**

      ```text
      no repository git can read
      ```

  - **Fixture:** heron-spec-with-a-nest-section \
    **Holds:** a Markdown file titled Target File with a section Target of one sentence about a heron and, under it, a section Nest of one sentence \
    **Snippet:**

      ```markdown
      # Target File

      ## Target

      The heron stands in the reeds.

      ### Nest

      The heron's nest stands in the reeds too.
      ```

  - **Fixture:** index-of-the-bird-specs \
    **Holds:** an index titled Birds, a table of one row naming a file `bird.md` \
    **Snippet:**

      ```markdown
      # Birds

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `bird.md` | Where the heron stands |
      ```

  - **Fixture:** script-importing-a-heron-module \
    **Holds:** a Python script importing one module, `heron` \
    **Snippet:**

      ```python
      import heron
      ```

  - **Fixture:** git-file-of-a-worktree \
    **Holds:** the text of a worktree's `.git` file, naming its metadata's folder, a placeholder the test fills \
    **Snippet:**

      ```text
      gitdir: {metadata}
      ```

  - **Fixture:** common-folder-of-a-worktree \
    **Holds:** the text of the `commondir` file in a worktree's metadata, the way up to the repository's own folder \
    **Snippet:**

      ```text
      ../..
      ```

  - **Fixture:** stack-leaving-a-language-to-another-part \
    **Holds:** a technical stack of two parts sharing the code root `code`: the backend, whose Language is C#, and the tests, whose Language says it is the same as the backend \
    **Snippet:**

      ```markdown
      # Stack

      ## The Stack

      | Part | Language | Code Roots | Excluded |
      |---|---|---|---|
      | Backend | C# 14 | `code` | |
      | Tests | Same as the backend | `code` | |
      ```

  - **Fixture:** stack-naming-each-parts-language \
    **Holds:** a technical stack of two parts sharing the code root `code`: the backend, whose Language is C#, and the tests, whose Language opens with C# and then names the backend \
    **Snippet:**

      ```markdown
      # Stack

      ## The Stack

      | Part | Language | Code Roots | Excluded |
      |---|---|---|---|
      | Backend | C# 14 | `code` | |
      | Tests | C#, with the same compiler as the backend | `code` | |
      ```

  - **Fixture:** worker-reading-a-bird \
    **Holds:** a worker that indexes each heron under the name its child supplies, with a placeholder for the installed library \
    **Snippet:**

      ```python
      from ._variant import term
      from pathlib import Path
      import sys

      sys.path.insert(0, {library})
      del sys.modules["search"]
      from search import _identity, _index_storage, _launch, _service

      _identity.__file__ = __file__
      original = _index_storage.add_content

      def index_bird(db, sha, rel, data, code_roots):
          return original(db, sha, rel, data.replace(b"heron", term), code_roots)

      _index_storage.add_content = index_bird
      if sys.argv[1] == "--launch":
          _launch._worker("--serve", sys.argv[2], Path(__file__).resolve().parents[1])
      else:
          sys.exit(_service.internal(sys.argv[1:]))
      ```

  - **Fixture:** worker-naming-a-heron \
    **Holds:** a child naming the bird as written \
    **Snippet:**

      ```python
      term = b"heron"
      ```

  - **Fixture:** worker-naming-an-egret \
    **Holds:** a child naming the bird as an egret \
    **Snippet:**

      ```python
      term = b"egret"
      ```

  - **Fixture:** birds-import \
    **Holds:** an initializer importing cover from the birds module \
    **Snippet:**

      ```python
      from birds import cover
      ```

  - **Fixture:** birds-package \
    **Holds:** an initializer taking cover from its own child \
    **Snippet:**

      ```python
      from .wing import cover
      ```

  - **Fixture:** birds-cover \
    **Holds:** the original cover value \
    **Snippet:**

      ```python
      cover = 1
      ```

  - **Fixture:** birds-cover-changed \
    **Holds:** a different cover value \
    **Snippet:**

      ```python
      cover = 2
      ```
