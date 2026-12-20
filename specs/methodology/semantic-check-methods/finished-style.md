## Finished Style

This check reads the prose, and each rule's why wherever it stands, for whether it reads as a finished spec.

**The candidates, then what it is given in full.** Where a candidate list comes with the check, the reader takes it as a guide and then reads in full what it is given, as [`specs/methodology/semantic-check-methods/main.md § Semantic Check Methods`](/specs/methodology/semantic-check-methods/main.md#semantic-check-methods) has a candidate list used. A candidate list holds nothing from a table or a heading, so the reader reads those whole.

**When a candidate is a finding.** A listed word is a finding only where it adds nothing to its sentence. An emphasis word is one example, tested as [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose) has one tested. A listed construction is a finding where it breaks the rule of [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose) that names it. A chain of "its" that leaves its noun unclear breaks one, and so does a semicolon that does not lean. A trade-off that passes the test of [`specs/methodology/spec-style/what-a-finished-spec-reads-like.md § Trade-offs Are Not Journey Language`](/specs/methodology/spec-style/what-a-finished-spec-reads-like.md#trade-offs-are-not-journey-language) is set aside, with that reason.

**What no list holds.** [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose) asks for things no script can list. The reader reads by meaning for:
- a sentence that says what a system or a person does without naming who does it;
- a term changed only for variety;
- a pattern of machine-written prose;
- an analogy that a rewrite removed, or one forced into a rule's clause;
- a spelling or a usage that is not American English, which is no finding in a quotation, a title or a name from outside the specs;
- an example in the canon taken from the application specs. Any listed path into the application specs is where to start. That section keeps one exception, which is no finding.

**A rule's why.** The reader reads each rule the unit states, a Unique Decision Table's rows, a row's `Why` cell and a construct's `Why` field among them, as [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why) has a why owed. A why owed and missing is a finding. A why given where the rule's what already shows it is a finding. A Unique table is never asked to justify its hit policy, as [`specs/methodology/modeling-constructs.md § Constructs § Decision Table`](/specs/methodology/modeling-constructs.md#decision-table) has only another hit policy state why.

**Reading a worked example.** Start at each instruction that a concrete case illustrates. Follow its citation and read the first record before the specimen. Check that the cited case teaches the behavior the instruction asks the reader to apply. Read the specimen independently of its label. Work the calculation or trace the check on the stated inputs, including an input its promise excludes. For an issue, verify the observable warning and its consequence. Check the correction as a separate case. Read tables, fences and unheaded prose for teaching passages that the structural check could miss. Judge them against [`specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction`](/specs/methodology/spec-style/clear-prose.md#example-introduction) and [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure § Citing a Worked Example`](/specs/methodology/scope/progressive-disclosure.md#citing-a-worked-example).

**The first read.** The reader reads each passage once, as the reader the passage is written for, by the test [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose) gives. A passage that takes a second read is a finding, and its fix is a rewrite for clarity, made as that section has one made.
