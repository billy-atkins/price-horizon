## Construct Choice and Form

Use the candidates as a guide under [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check). Each reading covers every applicable rule left to the reader by [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks § Construct choice and form`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#construct-choice-and-form), including rules for which the script found no candidate.

### Construct Selection

**What reading passage by passage misses.** Prose can read as complete where a construct would show a gap. So the reader gathers all of a rule's passages before judging its form, as [`specs/methodology/modeling-constructs.md § When to Use Which § A Rule's Passages`](/specs/methodology/modeling-constructs.md#a-rules-passages) has a rule read whole. The reader decides which form the rule needs even where the passage supplies none. A scenario cannot supply a missing construct, as explained in [`specs/methodology/acceptance-scenarios.md § Why a Scenario Is Not a Modeling Construct`](/specs/methodology/acceptance-scenarios.md#why-a-scenario-is-not-a-modeling-construct).

The reader asks:
- whether each input a script needs has the declared field or key that [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) requires, and whether the script can tell that the field or key is missing where only prose gives the value;
- whether prose sends the cases of one rule by two or more facts, or by one fact to more than two outcomes. [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) chooses a construct for such a rule. The reader judges this by meaning, since no fixed words mark it;
- whether a table is the construct that [`specs/methodology/modeling-constructs.md § When to Use Which § A Table's Construct`](/specs/methodology/modeling-constructs.md#a-tables-construct) gives it. Apply the rule for existing tables in [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which);
- whether the right construct models the rule, against [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which);
- whether a part hands its work to another construct where [`specs/methodology/modeling-constructs.md § When to Use Which § Combining Constructs`](/specs/methodology/modeling-constructs.md#combining-constructs) writes the handoff;
- whether a configured instance's section says an instance is checked when it is saved, as the written construct is, and whether a value a rule reads is taken as the rule's input. [`specs/methodology/modeling-constructs.md § When to Use Which § A Configured Instance`](/specs/methodology/modeling-constructs.md#a-configured-instance) has both;
- whether a construct section's prose states a rule the files could check, where an outcome the spec states depends on that rule and no check decides it. [`specs/methodology/modeling-constructs.md § Defining Constructs § Form or Prose`](/specs/methodology/modeling-constructs.md#form-or-prose) has such a rule written in a column, a field or a form of the construct. It also says how a construct gains one it lacks.

### Construct Correctness

Read each existing construct as a whole against the rules for its form. Include its declaration, parts, records and applicable interfaces. A construct extending another is read with its base, as the Extends field of [`specs/methodology/modeling-constructs.md § Constructs § Declared Construct`](/specs/methodology/modeling-constructs.md#declared-construct) has the two read. Check the written construct even when the rule needs another form. Each question about its contents stands on its own.

The reader asks:
- whether each construct's section heading names a thing, or asks the question the construct answers, and whether the construct's description says what it models to a reader meeting it for the first time, against [`specs/methodology/modeling-constructs.md § Constructs § Declared Construct`](/specs/methodology/modeling-constructs.md#declared-construct);
- whether the tables of a construct that extends another hold only what its base lacks, and whether the two read as one pass the checks of the construct's section, against [`specs/methodology/modeling-constructs.md § Constructs § Declared Construct`](/specs/methodology/modeling-constructs.md#declared-construct);
- whether a part's identifier, and a key a Spec of Record address names, are short and stay the same for the part's life, against [`specs/methodology/modeling-constructs.md § Constructs § Keyed Construct`](/specs/methodology/modeling-constructs.md#keyed-construct);
- whether a row's why stands in its table's `Why` column, never in prose after the table, against [`specs/methodology/modeling-constructs.md § Constructs § Tabular Construct`](/specs/methodology/modeling-constructs.md#tabular-construct);
- whether the why of a construct as a whole stands in the construct's `Why` field, never in prose after its table, against [`specs/methodology/modeling-constructs.md § Constructs § Construct`](/specs/methodology/modeling-constructs.md#construct).

### Reading an Expression

The reader asks whether each expression means what its construct says, as FEEL evaluates it. The reader checks `null` where a value may be absent or a type differs, and `and`, `or` and `not` with their three values, against [`specs/methodology/expressions.md § Expressions § FEEL § Null and Three-Valued Logic`](/specs/methodology/expressions.md#null-and-three-valued-logic). The reader checks how a date, a time or a duration combines against [`specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time`](/specs/methodology/expressions.md#arithmetic-and-time). The reader checks how a list, a context or a function is read against [`specs/methodology/expressions.md § Expressions § FEEL § Lists, Contexts and Functions`](/specs/methodology/expressions.md#lists-contexts-and-functions).

### Reading Time

Where a construct reads time, the reader asks whether it reads it as [`specs/methodology/modeling-constructs.md § Time`](/specs/methodology/modeling-constructs.md#time) says. The reader checks its clock, a value in force at an instant, a period a change falls within, a backdated or withdrawn instant, and a date kept on a month's last day or on a business day. For a job's run, the reader checks what a missed or a late run does. The table of trigger kinds in [`specs/methodology/modeling-constructs.md § Constructs § State Machine § What It Means`](/specs/methodology/modeling-constructs.md#what-it-means-1) says how a clock other than the wall clock is read.

### Reading a Decision Table

Against [`specs/methodology/modeling-constructs.md § Constructs § Decision Table`](/specs/methodology/modeling-constructs.md#decision-table) and the sections under it, the reader asks:
- whether a check of a request that [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) counts as a construct is written as [`specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Request Turned Away`](/specs/methodology/modeling-constructs.md#a-request-turned-away) has it;
- whether a condition cell holds only the test of its condition, with no comment that belongs in an annotation;
- whether an outcome cited in Reads means what the receiving construct takes it to mean;
- where a condition names its kinds in words only its table uses, whether its values cover every kind of case. If the kinds are defined by yes-or-no questions, [`specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Condition's Fact`](/specs/methodology/modeling-constructs.md#a-conditions-fact) has the condition written as those questions;
- where a cell tests against a fact, which rows a case reaches, and whether every case matches a row;
- whether a computed column expresses the intended quantity within the kind the script verified;
- whether a computed outcome cites an Algorithm where it needs a walk whose order changes it;
- whether an outcome that other conditions decide is a table of its own;
- under each hit policy for which that section asks it, whether the outcomes two rows give one case can both be carried out;
- whether the table's outcomes are values, and nothing in its evaluation acts;
- under a hit policy other than Unique, whether the table's Why states a fact of its own table that makes that hit policy the better one, read against the hit policy's row of the table of hit policies in [`specs/methodology/modeling-constructs.md § Constructs § Decision Table`](/specs/methodology/modeling-constructs.md#decision-table). A table turning a request away is read for the fact [`specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Request Turned Away`](/specs/methodology/modeling-constructs.md#a-request-turned-away) gives its hit policy;
- whether a tree of questions is written under Unique, as [`specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Tree of Questions`](/specs/methodology/modeling-constructs.md#a-tree-of-questions) has it.

### Reading a State Machine

Against [`specs/methodology/modeling-constructs.md § Constructs § State Machine`](/specs/methodology/modeling-constructs.md#state-machine) and the sections under it, the reader asks:
- where a state cannot stay once its work is done, whether every case takes a transition out of it;
- what a guard's fact means, and what a state's work is;
- for an exclusive choice, whether two of its guards can hold at once, and, where its state cannot stay, whether together they cover every case. The reader asks this where a guard compares a fact with another, where a guard is in a form of FEEL's the script leaves to reading, and where one occurrence can make several of the transitions' conditions true together;
- whether the declared facts a guard uses express the intended transition condition;
- whether a trigger is of the kind that [`specs/methodology/modeling-constructs.md § Constructs § State Machine § What It Means`](/specs/methodology/modeling-constructs.md#what-it-means-1) gives its case;
- whether an action whose outcome decides where the entity goes is written as a state's work, never as an effect;
- whether a terminal state's description states an outcome, never work;
- whether a protocol machine's states, transitions and reasons are as that section has them;
- whether a recurring trigger is written the same way each time;
- whether a trigger names only what happens and leaves any condition to a guard;
- whether any row lists several triggers;
- whether a Trigger Classes table lists every occurrence of its class and no other, and whether a state taking a class's trigger also takes one of the class's members, however its machine words that member;
- whether a state whose work is another machine's run says `governed by` it, and whether a trigger leaving that work is written where [`specs/methodology/modeling-constructs.md § Constructs § State Machine § A Submachine State`](/specs/methodology/modeling-constructs.md#a-submachine-state) places it.

### Reading an Algorithm

Against [`specs/methodology/modeling-constructs.md § Constructs § Algorithm`](/specs/methodology/modeling-constructs.md#algorithm), the reader asks:
- whether a loop or a comparison is folded into another step's work;
- whether a branch with nothing to do is written `continue`;
- whether a step's work in words computes a value a later step reads, or decides something, which [`specs/methodology/modeling-constructs.md § Constructs § Algorithm`](/specs/methodology/modeling-constructs.md#algorithm) gives to a computation and a comparison;
- whether a loop written `in any order` gives the same result whatever its order;
- whether a loop that leaves order open meets the conditions of [`specs/methodology/modeling-constructs.md § Constructs § Algorithm § A Loop's Order`](/specs/methodology/modeling-constructs.md#a-loops-order);
- where input or result order is left open and matters, whether a Constraint records that dependence under [`specs/methodology/modeling-constructs.md § Constructs § Ordered Construct`](/specs/methodology/modeling-constructs.md#ordered-construct);
- whether a fact read from another file is used as its record types it;
- whether a Terminates cell's number shrinks with each pass toward an end the step reaches, against [`specs/methodology/modeling-constructs.md § Constructs § Algorithm § A Loop That Must End`](/specs/methodology/modeling-constructs.md#a-loop-that-must-end);
- whether each value the system derives is read by a call given the current value. A path that still holds what the value was before a step changed its inputs is a finding;
- whether an Algorithm whose Runs When states an occurrence is in fact run on that occurrence;
- whether the Algorithm allows each rounding step;
- whether the rounding follows [`specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time`](/specs/methodology/expressions.md#arithmetic-and-time);
- whether money computed by multiplying or dividing reaches a part through a fact that holds decimal places;
- whether a result that depends on an order states that order;
- whether an item copied from a list is read from the list again once a step changes the list;
- whether each function a step calls is one of the kinds [`specs/methodology/modeling-constructs.md § Constructs § Algorithm`](/specs/methodology/modeling-constructs.md#algorithm) names.

### Reading a DAG

The reader asks each question about a DAG that [`specs/methodology/modeling-constructs.md § Constructs § DAG`](/specs/methodology/modeling-constructs.md#dag) leaves to reading, among its checks.

### Reading a Constraint

[`specs/methodology/modeling-constructs.md § Constructs § Constraint`](/specs/methodology/modeling-constructs.md#constraint) lists, among its checks, the questions about a Constraint that the script leaves to reading. The reader asks each of them of each rule.

### Reading a Basic Table

The reader asks:
- whether a header word that a script passed as a proper noun's own casing is a proper noun, against [`specs/methodology/modeling-constructs.md § Constructs § Basic Table`](/specs/methodology/modeling-constructs.md#basic-table);
- whether a Basic Table declares its natural key where its rows have one;
- whether it declares the columns every row must fill, against [`specs/methodology/modeling-constructs.md § Constructs § Basic Table`](/specs/methodology/modeling-constructs.md#basic-table).

### Reading a Record Type

The reader asks whether a record type is an entry written repeatedly or a closed set a spec defines. [`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form) says a schema of data the product stores is no record type.

### Reading a Check Declaration

Read the declaration and the fields of a check record. Apply the division of this work with Skill form in [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks § Construct choice and form`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#construct-choice-and-form).
