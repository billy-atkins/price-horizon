## Test Fixtures

**Records:**
  - **Fixture:** tide-answers-satisfied \
    **Holds:** a reader's answers finding Finished style satisfied over the rule of style and over the guide \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/style.md", "except": []}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      ```

  - **Fixture:** tide-answers-summaries-satisfied \
    **Holds:** a reader's answers finding Directory summary currency satisfied over the harbor posting file and its folder's index \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Directory summary currency", "file": "specs/harbor/posting.md", "except": []}
      {"kind": "satisfied", "check": "Directory summary currency", "file": "specs/harbor/index.md", "except": []}
      ```

  - **Fixture:** tide-answers-home-satisfied-with-further-reading \
    **Holds:** a reader's answers finding Whether the home holds the fact and Directory summary currency satisfied over the rule of style, and asking further reading of every pair for Whether the home holds the fact \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Whether the home holds the fact", "file": "docs/style.md", "except": []}
      {"kind": "satisfied", "check": "Directory summary currency", "file": "docs/style.md", "except": []}
      {"kind": "further", "check": "Whether the home holds the fact", "searches": "all", "reason": "the rule no longer gives the time alone"}
      ```

  - **Fixture:** tide-answers-satisfied-over-the-guide \
    **Holds:** a reader's answers finding Finished style satisfied over the guide alone \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      ```

  - **Fixture:** tide-answers-satisfied-over-the-rule \
    **Holds:** a reader's answers finding Finished style satisfied over the rule of style alone \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/style.md", "except": []}
      ```

  - **Fixture:** tide-answers-two-left-open \
    **Holds:** a reader's answers leaving the first two judgments of its share open, each undecided \
    **Snippet:**

      ```text
      {"kind": "answer", "judgment": "J1", "result": "open", "basis": "undecided"}
      {"kind": "answer", "judgment": "J2", "result": "open", "basis": "undecided"}
      ```

  - **Fixture:** tide-answers-rule-satisfied-neaps-open \
    **Holds:** a reader's answers finding Finished style satisfied over the rule of style and leaving the second judgment of its share open, the quarter moon's day not given \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/style.md", "except": []}
      {"kind": "answer", "judgment": "J2", "result": "open", "basis": "The quarter moon's day is not given."}
      ```

  - **Fixture:** tide-answers-first-left-open \
    **Holds:** a reader's answers leaving the first judgment of its share open, the quarter moon's day not given \
    **Snippet:**

      ```text
      {"kind": "answer", "judgment": "J1", "result": "open", "basis": "The quarter moon's day is not given."}
      ```

  - **Fixture:** tide-answers-candidate-declined-with-no-reason \
    **Holds:** a reader's answers declining the first candidate of its share with no reason, and finding Finished style and Ordinals and counts satisfied over both files \
    **Snippet:**

      ```text
      {"kind": "candidate", "candidate": "C1", "judgment": null, "reason": ""}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/style.md", "except": []}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      {"kind": "satisfied", "check": "Ordinals and counts", "file": "docs/style.md", "except": []}
      {"kind": "satisfied", "check": "Ordinals and counts", "file": "docs/tides.md", "except": []}
      ```

  - **Fixture:** tide-answers-candidate-declined \
    **Holds:** a reader's answers declining the first candidate of its share, the count restating no list, and finding Finished style and Ordinals and counts satisfied over both files \
    **Snippet:**

      ```text
      {"kind": "candidate", "candidate": "C1", "judgment": null, "reason": "The count restates no list."}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/style.md", "except": []}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      {"kind": "satisfied", "check": "Ordinals and counts", "file": "docs/style.md", "except": []}
      {"kind": "satisfied", "check": "Ordinals and counts", "file": "docs/tides.md", "except": []}
      ```

  - **Fixture:** tide-answers-uppercase-exception \
    **Holds:** a satisfied line for the tide guide with an empty `except` list and a second key `Except` naming J2 \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": [], "Except": ["J2"]}
      ```

  - **Fixture:** tide-answers-outside-their-form \
    **Holds:** a reader's answers of one finding in the answers' form, on the first judgment of its share, after six lines outside it: a line of prose, an answer with no basis, an answer naming a judgment the share does not hold, an answer with a result the form does not give, a line of an unknown kind and a satisfied line excepting a judgment the share does not hold \
    **Snippet:**

      ```text
      the guide reads well
      {"kind": "answer", "judgment": "J3", "result": "finding", "basis": ""}
      {"kind": "answer", "judgment": "J9", "result": "finding", "basis": "a judgment the share does not hold"}
      {"kind": "answer", "judgment": "J3", "result": "passed", "basis": "a result the form does not give"}
      {"kind": "verdict", "text": "clean"}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": ["J9"]}
      {"kind": "answer", "judgment": "J1", "result": "finding", "basis": "The rule names no time zone."}
      ```

  - **Fixture:** tide-answers-finding-and-observation \
    **Holds:** a reader's answers finding Finished style satisfied over the guide, with a finding on the first judgment of its share, the rule naming no time zone, and an observation that the guide never names the harbor \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      {"kind": "answer", "judgment": "J1", "result": "finding", "basis": "The rule names no time zone."}
      {"kind": "observation", "place": "docs/tides.md", "text": "The guide never names the harbor."}
      ```

  - **Fixture:** tide-answers-further-search \
    **Holds:** a reader's answers finding Finished style satisfied over the guide and asking further reading for it by one search of terms, for the slipway that floods \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      {"kind": "further", "check": "Finished style", "reason": "the slipway is named outside the change", "searches": [{"kind": "terms", "query": "slipway floods", "target": "current-operative-files"}]}
      ```

  - **Fixture:** tide-answers-further-all \
    **Holds:** a reader's answers finding Finished style satisfied over the guide and asking further reading for it of every place the check governs \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      {"kind": "further", "check": "Finished style", "searches": "all", "reason": "the rule changed"}
      ```

  - **Fixture:** tide-answers-search-as-pairs \
    **Holds:** a request for further reading with a list of pairs in place of a search object \
    **Snippet:**

      ```text
      {"kind": "further", "check": "Finished style", "searches": [[["kind", "terms"], ["query", "slipway"]]], "reason": "look for uses"}
      ```

  - **Fixture:** tide-answers-further-search-with-no-query \
    **Holds:** a reader's answers of one further line whose search holds no query \
    **Snippet:**

      ```text
      {"kind": "further", "check": "Finished style", "searches": [{"kind": "terms"}], "reason": "a search with no query"}
      ```

  - **Fixture:** tide-answers-further-search-of-the-working-files \
    **Holds:** a reader's answers of one further line whose search names the working files as its target \
    **Snippet:**

      ```text
      {"kind": "further", "check": "Finished style", "reason": "a search of the working files", "searches": [{"kind": "terms", "query": "slipway", "target": "working-files"}]}
      ```

  - **Fixture:** tide-answers-further-for-a-check-outside-the-share \
    **Holds:** a reader's answers of one further line naming Tide tables, a check its share does not hold \
    **Snippet:**

      ```text
      {"kind": "further", "check": "Tide tables", "searches": "all", "reason": "a check the share does not hold"}
      ```

  - **Fixture:** tide-answers-satisfied-over-a-check-outside-the-share \
    **Holds:** a reader's answers of one satisfied line naming Tide tables, a check its share does not hold \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Tide tables", "file": "docs/tides.md", "except": []}
      ```

  - **Fixture:** tide-citation-support \
    **Holds:** the tide reader relied on the section giving the time zone as well as the assigned rule \
    **Snippet:**

      ```text
      {"kind":"support","judgment":"J1","places":["docs/tides.md § Morning"]}
      ```

  - **Fixture:** spring-support \
    **Holds:** a support record for the named judgment, citing Spring Tides \
    **Snippet:**

      ```json
      {"kind": "support", "judgment": "LEFT", "places": ["docs/tides.md § Spring Tides"]}
      ```

  - **Fixture:** split-support \
    **Holds:** Finished style satisfied over the guide and both style files, the original judgment citing Spring Tides and the copy citing Neap Tides \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      {"kind": "answer", "judgment": "LEFT", "result": "satisfied"}
      {"kind": "support", "judgment": "LEFT", "places": ["docs/tides.md § Spring Tides"]}
      {"kind": "answer", "judgment": "RIGHT", "result": "satisfied"}
      {"kind": "support", "judgment": "RIGHT", "places": ["docs/tides.md § Neap Tides"]}
      ```

  - **Fixture:** location-finding \
    **Holds:** a pass on the guide and the original style rule with support at Spring Tides and a finding on its copy with support at Neap Tides \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      {"kind": "answer", "judgment": "LEFT", "result": "satisfied"}
      {"kind": "support", "judgment": "LEFT", "places": ["docs/tides.md § Spring Tides"]}
      {"kind": "answer", "judgment": "RIGHT", "result": "finding", "basis": "This copy omits the local time zone."}
      {"kind": "support", "judgment": "RIGHT", "places": ["docs/tides.md § Neap Tides"]}
      ```

  - **Fixture:** except-object \
    **Holds:** a satisfaction answer for Finished style over the guide with {} as its exception value \
    **Snippet:**

      ```json
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": {}}
      ```

  - **Fixture:** except-string \
    **Holds:** a satisfaction answer for Finished style over the guide with "" as its exception value \
    **Snippet:**

      ```json
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": ""}
      ```

  - **Fixture:** except-boolean \
    **Holds:** a satisfaction answer for Finished style over the guide with false as its exception value \
    **Snippet:**

      ```json
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": false}
      ```

  - **Fixture:** except-number \
    **Holds:** a satisfaction answer for Finished style over the guide with 0 as its exception value \
    **Snippet:**

      ```json
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": 0}
      ```

  - **Fixture:** except-null \
    **Holds:** a satisfaction answer for Finished style over the guide with null as its exception value \
    **Snippet:**

      ```json
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": null}
      ```

  - **Fixture:** tide-answers-candidate-satisfied \
    **Holds:** a candidate naming a satisfied judgment instead of a finding followed by satisfaction over the tide guide \
    **Snippet:**

      ```text
      {"kind": "candidate", "candidate": "C1", "judgment": "J2"}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      ```

  - **Fixture:** tide-answers-candidate-null \
    **Holds:** a candidate declined with a null reason followed by satisfaction over the tide guide \
    **Snippet:**

      ```text
      {"kind": "candidate", "candidate": "C1", "judgment": null, "reason": null}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      ```

  - **Fixture:** tide-answers-finding-null \
    **Holds:** a finding with a null basis followed by satisfaction over the tide guide \
    **Snippet:**

      ```text
      {"kind": "answer", "judgment": "J2", "result": "finding", "basis": null}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      ```

  - **Fixture:** tide-answers-numeric-query \
    **Holds:** a code structure search with an integer query followed by satisfaction over the tide guide \
    **Snippet:**

      ```text
      {"kind": "further", "check": "Finished style", "judgment": "J2", "reason": "look for uses", "searches": [{"kind": "code structure", "query": 1}]}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      ```

  - **Fixture:** split-missing \
    **Holds:** a pass over the file and its original style rule, supported by Spring Tides, with no answer for the copy \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/style.md", "except": []}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      {"kind": "answer", "judgment": "LEFT", "result": "satisfied"}
      {"kind": "support", "judgment": "LEFT", "places": ["docs/tides.md § Spring Tides"]}
      ```

  - **Fixture:** split-open \
    **Holds:** a pass over the file and its original style rule, supported by Spring Tides, with an open answer for the copy \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/style.md", "except": []}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      {"kind": "answer", "judgment": "LEFT", "result": "satisfied"}
      {"kind": "support", "judgment": "LEFT", "places": ["docs/tides.md § Spring Tides"]}
      {"kind": "answer", "judgment": "RIGHT", "result": "open", "basis": "Evidence missing"}
      {"kind": "support", "judgment": "RIGHT", "places": ["docs/tides.md § Neap Tides"]}
      ```

  - **Fixture:** split-unresolved \
    **Holds:** a pass over the file and its original style rule, supported by Spring Tides, with a missing support location for the copy \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/style.md", "except": []}
      {"kind": "satisfied", "check": "Finished style", "file": "docs/tides.md", "except": []}
      {"kind": "answer", "judgment": "LEFT", "result": "satisfied"}
      {"kind": "support", "judgment": "LEFT", "places": ["docs/tides.md § Spring Tides"]}
      {"kind": "answer", "judgment": "RIGHT", "result": "satisfied"}
      {"kind": "support", "judgment": "RIGHT", "places": ["docs/tides.md § Missing"]}
      ```

  - **Fixture:** split-retry \
    **Holds:** a retry satisfying Finished style for the copied style file \
    **Snippet:**

      ```text
      {"kind": "satisfied", "check": "Finished style", "file": "docs/styles.md", "except": []}
      ```

  - **Fixture:** tide-relationship-same \
    **Holds:** a reader returning same as the relationship between the guide and its rule \
    **Snippet:**

      ```text
      {"kind":"relationship","judgment":"J1","result":"same","basis":"Both give the time."}
      ```

  - **Fixture:** tide-relationship-different \
    **Holds:** a reader returning different as the relationship between the guide and its rule \
    **Snippet:**

      ```text
      {"kind":"relationship","judgment":"J1","result":"different","basis":"Flood versus time."}
      ```

  - **Fixture:** tide-relationship-open \
    **Holds:** a reader returning open as the relationship between the guide and its rule \
    **Snippet:**

      ```text
      {"kind":"relationship","judgment":"J1","result":"open","basis":"Uncertain."}
      ```

  - **Fixture:** tide-relationship-conflicting \
    **Holds:** a reader returning both same and different for one relationship \
    **Snippet:**

      ```text
      {"kind":"relationship","judgment":"J1","result":"same","basis":"Uncertain."}
      {"kind":"relationship","judgment":"J1","result":"different","basis":"Uncertain."}
      ```

  - **Fixture:** tide-finding-without-further-reading \
    **Holds:** a satisfied file with a finding on its source comparison in place of a request for further reading \
    **Snippet:**

      ```text
      {"kind":"satisfied","check":"Whether the home holds the fact","file":"docs/style.md","except":[]}
      {"kind":"answer","judgment":"JUDGMENT","result":"finding","basis":"docs/notes.md:3"}
      ```

  - **Fixture:** tide-observation-null-place \
    **Holds:** an observation with a null place \
    **Snippet:**

      ```text
      {"kind":"observation","place":null,"text":"The guide omits the harbor."}
      ```

  - **Fixture:** tide-observation-null-text \
    **Holds:** an observation with null text \
    **Snippet:**

      ```text
      {"kind":"observation","place":"docs/tides.md","text":null}
      ```
