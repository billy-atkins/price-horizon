## Test Fixtures

**Records:**
  - **Fixture:** result-as-the-search-wrote-it \
    **Holds:** a search's result of the word reeds over the operative files as they stand, one place, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-8ae3b806 \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** result-whose-place-was-changed \
    **Holds:** a search's result of the word reeds over the operative files as they stand, one place, naming line 4, its key ending with the hash the result has when that place names line 5 \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-8ae3b806 \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 4
      ```

  - **Fixture:** cited-sections-listing \
    **Holds:** a listing of cited sections over the operative files as they stand, one place saying what it refers to, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** cited-sections-query-de57d7-a235776b \
          **Kind:** cited sections \
          **Query:**  \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each citing place, by what it cites \
          **Completeness:** complete \
          **Places:**
            - `specs/forms.md § Citations` line 7 cites `specs/target.md § Target`
      ```

  - **Fixture:** cited-sections-listing-of-the-kind-citers \
    **Holds:** a listing of cited sections over the operative files as they stand, its Kind written citers and its one place saying what it refers to, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** cited-sections-query-de57d7-db91e802 \
          **Kind:** citers \
          **Query:**  \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each citing place, by what it cites \
          **Completeness:** complete \
          **Places:**
            - `specs/forms.md § Citations` line 7 cites `specs/target.md § Target`
      ```

  - **Fixture:** result-whose-snapshot-is-no-code \
    **Holds:** a search's result of the word reeds over the operative files as they stand, its Snapshot written as words, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-732af77b \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Snapshot:** the-files-as-i-found-them \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** result-holding-no-snapshot \
    **Holds:** a search's result of the word reeds over the operative files as they stand, holding no Snapshot, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-69f90aef \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** committed-result-naming-its-last-commit \
    **Holds:** a result of the word reeds over the operative files as a commit held them, holding the Last Commit it read and no Commit \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-37ab1e-0de8b2bd \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** committed-operative-files \
          **Last Commit:** 4b825dc642cb6eb9a060e54bf8d69288fbee4904 \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** committed-result-naming-the-commit-asked-for \
    **Holds:** a result of the word reeds over the operative files as a commit held them, holding the Commit its asker named and no Last Commit \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-1b2436-0cf9805e \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** committed-operative-files \
          **Commit:** 4b825dc642cb6eb9a060e54bf8d69288fbee4904 \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** committed-result-naming-no-commit \
    **Holds:** a result of the committed operative files holding neither a Commit nor a Last Commit, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-37ab1e-306ba3c5 \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** committed-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** committed-result-naming-both-commits \
    **Holds:** a result of the committed operative files holding both a Commit and a Last Commit, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-37ab1e-5a2d0e90 \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** committed-operative-files \
          **Commit:** 4b825dc642cb6eb9a060e54bf8d69288fbee4904 \
          **Last Commit:** 4b825dc642cb6eb9a060e54bf8d69288fbee4904 \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** current-result-naming-a-commit \
    **Holds:** a result of the operative files as they stand holding a Commit, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-1b2436-a806006d \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Commit:** 4b825dc642cb6eb9a060e54bf8d69288fbee4904 \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** working-files-result-naming-its-paths \
    **Holds:** a result of the word heron over the working files, narrowed to the one path it was given, holding the snapshot code of the operative files it read against \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-heron-9f08a0-a7a1d782 \
          **Kind:** terms \
          **Query:** heron \
          **Target:** working-files \
          **Narrowed To:**
            - `.ai/plans/design-specs`

          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `heron`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `.ai/plans/design-specs/a-design.md § The Problem` line 5

          **Operative Snapshot:** 7c1d0e94a3b25f68
      ```

  - **Fixture:** working-files-result-naming-no-path \
    **Holds:** a result of the word heron over the working files holding no Narrowed To and the snapshot code of the operative files it read against, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-heron-9f08a0-f752e642 \
          **Kind:** terms \
          **Query:** heron \
          **Target:** working-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `heron`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `.ai/plans/design-specs/a-design.md § The Problem` line 5

          **Operative Snapshot:** 7c1d0e94a3b25f68
      ```

  - **Fixture:** working-files-result-holding-no-operative-snapshot \
    **Holds:** a result of the word heron over the working files naming the path it was given and holding no Operative Snapshot, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-heron-9f08a0-c2cb2c54 \
          **Kind:** terms \
          **Query:** heron \
          **Target:** working-files \
          **Narrowed To:**
            - `.ai/plans/design-specs`

          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `heron`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `.ai/plans/design-specs/a-design.md § The Problem` line 5
      ```

  - **Fixture:** current-result-holding-an-operative-snapshot \
    **Holds:** a result of the word reeds over the operative files as they stand holding an Operative Snapshot, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-60992c2c \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5

          **Operative Snapshot:** 7c1d0e94a3b25f68
      ```

  - **Fixture:** ranked-result-holding-its-part \
    **Holds:** a ranked result by meaning holding two places as the part 41 to 42 of its ranking \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are a part of a ranking, and never every place.

      **Records:**
        - **Result:** meaning-the-heron-waits-8d8de2-1883da23 \
          **Kind:** meaning \
          **Query:** The heron waits. \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** as asked \
          **Completeness:** ranked \
          **Ranking Part:** 41 to 42 \
          **Places:**
            - `specs/birds.md § The Heron` line 5
            - `specs/birds.md § The Egret` line 9
      ```

  - **Fixture:** ranked-result-whose-part-holds-more-places \
    **Holds:** a ranked result by meaning whose Ranking Part is 41 to 70 and which holds two places, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are a part of a ranking, and never every place.

      **Records:**
        - **Result:** meaning-the-heron-waits-8d8de2-f8dfd608 \
          **Kind:** meaning \
          **Query:** The heron waits. \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** as asked \
          **Completeness:** ranked \
          **Ranking Part:** 41 to 70 \
          **Places:**
            - `specs/birds.md § The Heron` line 5
            - `specs/birds.md § The Egret` line 9
      ```

  - **Fixture:** ranked-result-past-the-ranking \
    **Holds:** a ranked result by meaning holding no place, its Ranking Part none \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are a part of a ranking, and never every place.

      **Records:**
        - **Result:** meaning-the-heron-waits-8d8de2-d678aba2 \
          **Kind:** meaning \
          **Query:** The heron waits. \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** as asked \
          **Completeness:** ranked \
          **Ranking Part:** none \
          **Places:** none
      ```

  - **Fixture:** terms-result-holding-a-place-words-apart \
    **Holds:** a search's result of the phrase run again over the operative files as they stand, asked by default, one place where its words stand together and one marked words apart, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-run-again-802564-9339e5e5 \
          **Kind:** terms \
          **Query:** run again \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `run again`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
            - `specs/target.md § Target` line 7 words apart
      ```

  - **Fixture:** terms-result-asked-for-exact \
    **Holds:** a search's result of the phrase run again over the operative files as they stand, asked for exact, one place, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-run-again-e159df-0a177864 \
          **Kind:** terms \
          **Query:** run again \
          **Exact:** true \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `run again`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** terms-result-whose-exact-is-neither-true-nor-false \
    **Holds:** a search's result of the phrase run again whose Exact is maybe, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-run-again-e159df-66b53e60 \
          **Kind:** terms \
          **Query:** run again \
          **Exact:** maybe \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `run again`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** terms-result-stating-the-default \
    **Holds:** a result by terms with a matching content hash that states the default for Exact \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-run-again-e159df-885fbc0d \
          **Kind:** terms \
          **Query:** run again \
          **Exact:** false \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `run again`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** meaning-result-asked-for-exact \
    **Holds:** a ranked result by meaning holding an Exact of true, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are a part of a ranking, and never every place.

      **Records:**
        - **Result:** meaning-the-heron-waits-b9afa7-81ec1cfd \
          **Kind:** meaning \
          **Query:** The heron waits. \
          **Exact:** true \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** as asked \
          **Completeness:** ranked \
          **Ranking Part:** 1 to 1 \
          **Places:**
            - `specs/target.md § Target` lines 3-5
      ```

  - **Fixture:** missing-source-line \
    **Holds:** a saved result with a correct content hash and a source's Spec of Record address missing its line number \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-711a0384 \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md`
      ```

  - **Fixture:** descending-source-lines \
    **Holds:** a saved result with a correct content hash and a source range whose last line precedes its first \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-b432bb69 \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md` lines 20-2
      ```

  - **Fixture:** unterminated-missing-source-line \
    **Holds:** a JSON string encoding a saved result that ends immediately after a hit with no source line \
    **Snippet:**

      ```json
      "# Search Result\n\nThe places are places to read, never findings. They are every place the search found.\n\n**Records:**\n  - **Result:** terms-reeds-e72fd3-9a8902ca \\\n    **Kind:** terms \\\n    **Query:** reeds \\\n    **Target:** current-operative-files \\\n    **Snapshot:** 2f509deed56230ca \\\n    **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \\\n    **Completeness:** complete \\\n    **Places:**\n      - `specs/target.md`"
      ```

  - **Fixture:** blank-source-citation \
    **Holds:** a saved result whose line number follows a source span holding a space \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-3aa62f89 \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - ` ` line 1
      ```

  - **Fixture:** result-of-neither-completeness \
    **Holds:** a result of the word reeds whose Completeness is `partial`, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-59d5d7fb \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** partial \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** result-stating-the-default-coverage \
    **Holds:** a result of the word reeds closing with a Coverage of `"unverified"`, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-3d7ece6f \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5

          **Coverage:** "unverified"
      ```

  - **Fixture:** result-holding-a-field-of-no-form \
    **Holds:** a result of the word reeds holding a field named Reader after its Target, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-6a3212ea \
          **Kind:** terms \
          **Query:** reeds \
          **Target:** current-operative-files \
          **Reader:** the one who asked \
          **Snapshot:** 2f509deed56230ca \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```

  - **Fixture:** result-whose-fields-are-out-of-order \
    **Holds:** a result of the word reeds whose Snapshot stands before its Target, its key ending with the hash of its content \
    **Snippet:**

      ```markdown
      # Search Result

      The places are places to read, never findings. They are every place the search found.

      **Records:**
        - **Result:** terms-reeds-e72fd3-dbde880d \
          **Kind:** terms \
          **Query:** reeds \
          **Snapshot:** 2f509deed56230ca \
          **Target:** current-operative-files \
          **Run As:** each form searched as a phrase, every word reduced to its stem and every identifier split into its words: `reeds`. The glossary gives the term no other name \
          **Completeness:** complete \
          **Places:**
            - `specs/target.md § Target` line 5
      ```
