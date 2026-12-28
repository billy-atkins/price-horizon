## Clear Prose

Clear prose is measured by the effort it costs its primary reader. The shorter passage is not always the clearer one.

The working files are written to this section like any other file. No audit reads them for it, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) records. Each serves the work in progress. None is committed ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)).

Each kind of file this section reaches is written for a primary reader. It still serves its secondary reader. The readers of each kind of file:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Files \
**Annotations:** Why

| Files | Primary reader | Secondary reader | Can Assume | Why |
|---|---|---|---|---|
| The product specs | a product owner | an agent | the domain and the product's own terms, and no implementation vocabulary | |
| The technical specs | a software engineer | an agent | common engineering terms, and the product specs it cites | |
| "The methodology", "[`specs/architecture.md`](/specs/architecture.md)", "`specs/index.md`", "`specs/application/index.md`" | a practitioner, a software engineer designing a project's specs | an agent | software engineering and the standards the canon registers, and no term of the methodology's own until it is defined | |
| "The agent instructions", "The skills" | a cold agent | a software engineer | only what the step cites | a software engineer designs them, deciding what they say and approving them. An agent writes them for a cold agent. In the end, they are judged by how an agent behaves under them |
| The documentation | a person evaluating the project's work, an engineering leader among them | a software engineer deciding whether to adopt it | software engineering, and nothing of the project's own until it is introduced | |
| The working files | the user steering the work | a cold agent reviewing it | the work in hand and its own record | |

**A formal register.** Spec of Record writes formally, the documentation included. No file in scope uses a contraction. See example [`§ Clear Prose § Example of writing a formal negative`](#example-of-writing-a-formal-negative). See example [`§ Clear Prose § Example of contracting a formal negative`](#example-of-contracting-a-formal-negative). A contraction suits informal writing between people. These files are professional work. A title, a name or a quotation is written as it stands, contraction and all. Quotation marks are straight. That is the form a script matches. A sentence takes a period, a comma, a colon or parentheses where a dash might stand. The em dash has become a mark of machine-written text.

**American English.** Spec of Record is written in American English, in both its spelling and its usage. A script's comments and the messages the script prints are written in it too. One spelling throughout lets a reader meet one author. It also lets a search for a word find every use of the word. A word is spelled as Merriam-Webster spells it. Where Merriam-Webster gives two spellings, the word takes the first ([`specs/methodology/external-references.md § External References [Name: Merriam-Webster]`](/specs/methodology/external-references.md#external-references)). A usage that turns on context follows American English. See example [`§ Clear Prose § Example of spelling common terms in American English`](#example-of-spelling-common-terms-in-american-english). See example [`§ Clear Prose § Example of using American agreement and time expressions`](#example-of-using-american-agreement-and-time-expressions).

**A name from outside.** A name from outside the specs keeps its spelling, a British form or a typo included, as a title and a quotation do. Such a name is a standard's, a product's, or one that code already holds, whether in a skill's scripts or in the product's code: an identifier, a database column, an API field or a package. A name the specs give, such as a heading's, a state's or a fact's, is written in American English. A name the specs take from code, such as a state named for a value code holds, is spelled as the code holds it. A name the project holds is respelled only when the user requests or approves it. What an agent does on noticing a misspelled one is decided by [`§ Clear Prose § What Becomes of a Misspelled Name`](#what-becomes-of-a-misspelled-name).

**Filler.** Filler, a point made twice, and commentary on the writing itself are cut. Every word read costs the reader, and costs an agent tokens too. [`specs/methodology/spec-style/what-a-finished-spec-reads-like.md § What a Finished Spec Reads Like`](/specs/methodology/spec-style/what-a-finished-spec-reads-like.md#what-a-finished-spec-reads-like) covers the commentary.

**What carries the reader.** A word that carries meaning, or carries the reader from one idea to the next, stays. Prose cut too far fails as surely as prose padded out. Minified code is shorter than its source and unreadable. Minifying removes what a reader uses and a machine does not need. What minified code removes, and what too-terse prose drops in its place:

**Reference Key:** Minified Code Removes \
**Required:** Too-terse Prose Drops

| Minified Code Removes | Too-terse Prose Drops |
|---|---|
| meaningful names, leaving `a` and `b` | the term, leaving a pronoun |
| comments saying why | "because" and "so", and the reason linking two facts, where [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why) has a why owed |
| line breaks between statements | the period between ideas |
| white space and structure | paragraph breaks, lists and headings showing how ideas relate |

**A sentence's ideas.** A sentence holds one idea. It usually comes to hold several through a chain of qualifying clauses: a main clause, then clause after clause joined by commas, each qualifying the one before. Each clause is easy to write. The whole is hard to read. See example [`§ Clear Prose § Example of describing how a job orders records`](#example-of-describing-how-a-job-orders-records). See example [`§ Clear Prose § Example of the fault in describing how a job orders records`](#example-of-the-fault-in-describing-how-a-job-orders-records). A finished sentence can also grow a tail: a clause opening with ", meaning", ", ensuring" or ", unlike". The chain and the tail are split into sentences. Where the parts are alike, they are split into a list instead.

**A reason.** A sentence may carry the reason for what it states, as one clause joined by "because", "since" or "so". The statement and its reason then count as one idea. Where either has a further clause of its own, the statement and the reason each take a sentence. The later of the two opens with a word that keeps the link, as "So" opens a statement that follows its reason. See example [`§ Clear Prose § Example of explaining a retry`](#example-of-explaining-a-retry). See example [`§ Clear Prose § Example of the fault in explaining a retry`](#example-of-the-fault-in-explaining-a-retry).

**Rhythm.** A paragraph of long sentences with no short one between reads as machine-made, and tires the reader. People mix short sentences with long ones. A short sentence gives the reader a place to rest. See example [`§ Clear Prose § Example of breaking a run of long sentences`](#example-of-breaking-a-run-of-long-sentences).

**A comma splice.** Two complete statements joined only by a comma become two sentences. A reader takes a comma for a pause inside one statement, and stumbles when a second statement follows it. See example [`§ Clear Prose § Example of separating statements about an index`](#example-of-separating-statements-about-an-index). See example [`§ Clear Prose § Example of the fault in separating statements about an index`](#example-of-the-fault-in-separating-statements-about-an-index).

**A semicolon.** A sentence ends with a period by default. A semicolon joins a clause that leans on the one before it. Standing as a sentence of its own, such a clause would have to restate what the clause before it established. See example [`§ Clear Prose § Example of using a semicolon for an omitted verb`](#example-of-using-a-semicolon-for-an-omitted-verb). See example [`§ Clear Prose § Example of joining independent cache statements`](#example-of-joining-independent-cache-statements). See example [`§ Clear Prose § Example of separating independent cache statements`](#example-of-separating-independent-cache-statements). A semicolon never separates items in running prose. Items that hold commas of their own become a list.

**A contrast.** A sentence states what a thing is. A contrast makes the reader hold two things to learn one. So what a thing is not is stated only where [`specs/methodology/spec-style/what-a-finished-spec-reads-like.md § Trade-offs Are Not Journey Language § Which Comparisons Pass`](/specs/methodology/spec-style/what-a-finished-spec-reads-like.md#which-comparisons-pass) has the comparison pass. It is then one short phrase in the sentence, such as "X, not Y" or "X rather than Y". It takes a sentence of its own where Y needs a clause. "Not just X, but Y" states two things, and becomes two statements. See example [`§ Clear Prose § Example of describing the cache contents`](#example-of-describing-the-cache-contents). See example [`§ Clear Prose § Example of the fault in describing the cache contents`](#example-of-the-fault-in-describing-the-cache-contents).

**A rule's wording.** A rule says what holds. The reader acts on what holds. "Never" is kept for a prohibition that is itself the rule. A "never X, always Y" pair drops whichever half the other already says. Each half adds a thing for the reader to hold. See example [`§ Clear Prose § Example of stating a field requirement`](#example-of-stating-a-field-requirement). See example [`§ Clear Prose § Example of the fault in stating a field requirement`](#example-of-the-fault-in-stating-a-field-requirement).

**The actor.** A sentence describing what a system or a person does names who does it. The reader then knows where to look when the result is wrong. A rule may take the passive when its subject is the thing it governs. See example [`§ Clear Prose § Example of identifying the writer of a payslip`](#example-of-identifying-the-writer-of-a-payslip). See example [`§ Clear Prose § Example of omitting the writer of a payslip`](#example-of-omitting-the-writer-of-a-payslip). See example [`§ Clear Prose § Example of making a citation the subject of its rule`](#example-of-making-a-citation-the-subject-of-its-rule).

**A pronoun.** A chain of "its" makes the reader work out which noun each pronoun means. Where two nouns could be meant, or the noun is more than a clause back, the noun is named again. "Its own" and "itself" are dropped wherever "its", or nothing, says the same. See example [`§ Clear Prose § Example of identifying a field owner`](#example-of-identifying-a-field-owner). See example [`§ Clear Prose § Example of the fault in identifying a field owner`](#example-of-the-fault-in-identifying-a-field-owner).

**A term.** A term is defined where it first appears. It is used the same way after it. A word is never varied for variety. A reader and an agent alike take a new word to mean a new thing. See example [`§ Clear Prose § Example of renaming the queue mid-description`](#example-of-renaming-the-queue-mid-description). So "step" names an item of work carried out in an order, as a workflow's, an Algorithm's, a scenario's or a plan's is. The glossary's step back is a term of its own. A thing kept logically the same as what it follows, as a materialized view is kept with its sources, is in sync or out of sync with it, never in step.

**Emphasis words and generic terms.** A word or phrase stays only where it is natural and adds real value to its sentence. An emphasis word goes when deleting it does not change the meaning. See example [`§ Clear Prose § Example of specifying the capacity an organization needs`](#example-of-specifying-the-capacity-an-organization-needs). See example [`§ Clear Prose § Example of the fault in specifying the capacity an organization needs`](#example-of-the-fault-in-specifying-the-capacity-an-organization-needs). No term in the Emphasis Words and Generic Terms tables is banned. None has a stock replacement either. A stock word soon becomes the next overused term. Each table names a term and why it tends to go wrong. The author finds the right words for the sentence, often none.

**Table Name:** Emphasis Words \
**Reference Key:** Term \
**Required:** Why

| Term | Why |
|---|---|
| actually | adds an unneeded correction or contrast |
| exactly | validates or reinforces a point, where it states no count or match |
| just | softens a statement or makes a complex thing sound small |
| genuinely | adds artificial sincerity or enthusiasm |
| deliberately | makes an ordinary decision sound strategic |
| simply | presents a complex topic as straightforward |
| really | adds generic emphasis |
| truly | adds emotional emphasis without substance |
| clearly | asserts certainty instead of showing it |
| obviously | assumes something is self-evident |
| crucially | emphasizes a point artificially |
| importantly | introduces information as significant without showing why |
| essentially | summarizes or simplifies |
| fundamentally | makes an observation sound more profound than it is |
| basically | introduces a simplified explanation |

**Table Name:** Generic Terms \
**Reference Key:** Term \
**Required:** Why

| Term | Why |
|---|---|
| leverage | a grander word for using something |
| robust | a vague claim of quality |
| seamless | generic marketing language |
| transformative | exaggerates significance |
| elevate | a vague claim of improvement |
| unlock | marketing-style exaggeration |
| navigate | a worn metaphor for handling complexity |
| landscape | a vague reference to an industry or a setting |
| nuanced | an unneeded qualification |
| underscore | a grander word for showing |
| foster | a corporate-sounding word for encouraging |
| delve | a tell of machine-written text |
| pivotal | exaggerates significance |
| comprehensive | a vague claim of completeness |
| holistic | a vague claim of completeness |
| streamline | a vague claim of improvement |
| crucial | emphasizes artificially |
| serves as | a roundabout "is" |
| stands as | a roundabout "is" |
| in short | a formulaic summary |
| it is worth noting | an unneeded introduction |
| at its core | an artificially profound introduction |
| the key takeaway | a formulaic summary |

**Patterns of machine-written prose.** Each pattern of machine-written prose is read for and removed:
- a slogan closing a paragraph, a point already made restated in a form no reader can apply. See example [`§ Clear Prose § Example of closing a paragraph with a slogan`](#example-of-closing-a-paragraph-with-a-slogan);
- a matching triplet listed for its cadence where one item is meant. See example [`§ Clear Prose § Example of adding unsupported qualities to a service`](#example-of-adding-unsupported-qualities-to-a-service);
- stacked abstractions where a concrete noun would do. See example [`§ Clear Prose § Example of hiding a decision in abstract nouns`](#example-of-hiding-a-decision-in-abstract-nouns).

Each spends the reader's attention on cadence instead of content.

**An analogy.** The canon teaches by two means. An analogy teaches a concept, through something its reader already knows. An example teaches applying it, showing the concept at work in a case its reader recognizes. What is familiar depends on who is reading. The author chooses one for the file's primary reader, as the table of readers in this section names that reader and what it can assume. Analogies are kept. An analogy that follows its rule is no slogan and no point made twice. It carries the rule to the reader by another road, where a slogan only restates it. So a rewrite never removes one to shorten a passage. An analogy is added where a rule's why is owed, as [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why) has one owed. In the specs, the agent instructions and the skills, an analogy follows the rule it explains, in a sentence of its own. They are read to look a rule up. In the documentation, an analogy may lead. The documentation is read to learn. An analogy is never wedged into a rule's clause. There it competes with the rule.

**An example in the canon.** An example in the canon is never drawn from the application specs, from their files, domains or vocabulary. The one exception is a mention of the project the canon is checked in, which illustrates no rule. An example drawn from the application specs lands only with an agent that has already read them. A cold agent loads only what its step needs, and often has not read them. An example from outside the house lands with any agent, from the agent's training. The methodology may illustrate itself. Its standalone collection of examples sits in [`specs/methodology/examples/`](/specs/methodology/examples), as [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure) places one.

**Words a reader knows.** A rule is written in words its reader can apply without looking anything up. Where its words alone leave the reader unsure, it gives an example of what passes and what fails. See example [`specs/methodology/modeling-constructs.md § Constructs § Declared Construct § Example of naming a payroll construct`](/specs/methodology/modeling-constructs.md#example-of-naming-a-payroll-construct). See example [`specs/methodology/modeling-constructs.md § Constructs § Declared Construct § Example of naming a construct for an activity`](/specs/methodology/modeling-constructs.md#example-of-naming-a-construct-for-an-activity). A term the canon adopts from a standard it registers, or defines in its glossary, is the reader's own once cited. A term from a discipline the reader need not know is not.

**What a rewrite keeps.** A rewrite for clarity changes how a passage reads. What the passage states stays as it was. A passage that cannot be made clear without changing what it states needs a change to the design. A rewrite keeps each rule's why where one is written, as [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why) has it written. It keeps the structure: the constructs, the fields, the lead-ins and the references. They make the text checkable. They serve the agent, while the sentences serve the person. In the documentation, a rewrite keeps the author's plain phrasing, and the voice [`§ Clear Prose § Documentation's Voice`](#documentations-voice) gives the passage. A rewrite that is shorter but needs a second read has failed, as minified code does.

**The test.** The primary reader, arriving cold, understands the passage on the first read.

### What Becomes of a Misspelled Name

Respelling a name the project holds changes what other code, stored data, a test or a user relies on, as an extract feeding a data warehouse relies on a column's name. What an agent does when it notices a British form or a typo in a name from outside the specs:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Does the project hold the name?, Is the system in production? \
**Annotations:** Why

| Does the project hold the name? | Is the system in production? | What the agent does | Why |
|---|---|---|---|
| false | - | leaves the name as it stands | |
| true | false | tells the user what a respelling would change, and recommends the respelling | a respelling then changes little but the code and its specs |
| true | true | tells the user what a respelling would change, and leaves the user to weigh whether it is worth its cost | a respelling then changes every consumer of the name |

### Documentation's Voice

Documentation is written for its reader. It may draw its examples from the application specs. They are the worked example a newcomer learns the methodology from. A signed account of the work's origins is kept apart from the rest of the documentation. The voice each passage of the documentation takes:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Passage \
**Default Output:** any voice but the author's "I"

| Passage | Voice |
|---|---|
| a guide walking the reader through a task | the reader addressed as "you" |
| an explanation of how something works | a neutral voice |
| an introduction of the author | the author's "I" |
| a signed account of the work's origins | the author's "I" |

### Example Introduction

An Example Introduction tells a reader what a worked example teaches, before the reader meets the example itself.

Every worked example in the canon stands in a section of its own, whether it sits in the collection or inside an instruction. The section's heading describes the case and opens with `Example of`, from a file's first worked example onward. It is never the heading of the file or the topic. A further worked example is added as a sibling of the first, whose title and lineage stay as they are. The first child section holds the Example Introduction. The sibling section after it holds the specimen. A faulty case and its correction are two worked examples. Headings printed inside a specimen belong to that specimen. An instruction refers to a worked example as [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure § Referring to a Worked Example`](/specs/methodology/scope/progressive-disclosure.md#referring-to-a-worked-example) has it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Example Introductions \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the example's identifying name |
| Purpose | false | true | | "Example to follow", "Issue to recognize" | how the reader uses the example |
| Expected Behavior | false | true | | text | what the correct calculation, wording or check would do |
| Warning Sign | false | where Purpose is `Issue to recognize` | | text | what the reader can observe going wrong |
| Consequence | false | where Purpose is `Issue to recognize` | | text | what follows from the fault |

#### Script Checks

**Records:**
  - **Name:** example-opens-with-introduction \
    **Tests:** each worked example in the canon stands under a heading of its own opening with `Example of`, and starts with one introduction of its own in the declared form, before its specimen \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`

### Example of describing how a job orders records

#### Example Introductions

**Records:**
  - **Name:** describing-how-a-job-orders-records \
    **Purpose:** Example to follow \
    **Expected Behavior:** Give each operation and its actor a sentence.

#### Specimen

The job reads the queue. The loader fills it. Each record carries a batch number. The job orders the records by that number.

### Example of the fault in describing how a job orders records

#### Example Introductions

**Records:**
  - **Name:** the-fault-in-describing-how-a-job-orders-records \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Give each operation and its actor a sentence. \
    **Warning Sign:** Successive clauses qualify different nouns. \
    **Consequence:** A reader has to trace the clauses back to find what orders the records.

#### Specimen

The job reads the queue, which the loader fills, whose records carry a batch number, used to order them.

### Example of explaining a retry

#### Example Introductions

**Records:**
  - **Name:** explaining-a-retry \
    **Purpose:** Example to follow \
    **Expected Behavior:** Keep the reason when splitting an action from its cause.

#### Specimen

The network between the data center and the bank drops packets under heavy load. So the payment service retries each request up to three times. It waits longer before each retry.

### Example of the fault in explaining a retry

#### Example Introductions

**Records:**
  - **Name:** the-fault-in-explaining-a-retry \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Keep the reason when splitting an action from its cause. \
    **Warning Sign:** The statement already has a second clause when its reason is added. \
    **Consequence:** A reader holds the whole action in mind before meeting its cause.

#### Specimen

The payment service retries each request up to three times, waiting longer before each retry, because the network between the data center and the bank drops packets under heavy load.

### Example of separating statements about an index

#### Example Introductions

**Records:**
  - **Name:** separating-statements-about-an-index \
    **Purpose:** Example to follow \
    **Expected Behavior:** Use a period between complete statements.

#### Specimen

The index is rebuilt nightly. It is stale by noon.

### Example of the fault in separating statements about an index

#### Example Introductions

**Records:**
  - **Name:** the-fault-in-separating-statements-about-an-index \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Use a period between complete statements. \
    **Warning Sign:** Only a comma separates two complete statements. \
    **Consequence:** The reader expects the first statement to continue.

#### Specimen

The index is rebuilt nightly, it is stale by noon.

### Example of using a semicolon for an omitted verb

#### Example Introductions

**Records:**
  - **Name:** using-a-semicolon-for-an-omitted-verb \
    **Purpose:** Example to follow \
    **Expected Behavior:** The second clause relies on the first for its verb.

#### Specimen

Reads go to the replica; writes, to the primary.

### Example of joining independent cache statements

#### Example Introductions

**Records:**
  - **Name:** joining-independent-cache-statements \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Give each complete statement a sentence. \
    **Warning Sign:** The second clause stands by itself. \
    **Consequence:** The punctuation suggests a dependency the text does not establish.

#### Specimen

The cache is warm; requests return quickly.

### Example of separating independent cache statements

#### Example Introductions

**Records:**
  - **Name:** separating-independent-cache-statements \
    **Purpose:** Example to follow \
    **Expected Behavior:** Both clauses stand as sentences.

#### Specimen

The cache is warm. Requests return quickly.

### Example of describing the cache contents

#### Example Introductions

**Records:**
  - **Name:** describing-the-cache-contents \
    **Purpose:** Example to follow \
    **Expected Behavior:** State what the cache stores.

#### Specimen

The cache holds pages.

### Example of the fault in describing the cache contents

#### Example Introductions

**Records:**
  - **Name:** the-fault-in-describing-the-cache-contents \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** State what the cache stores. \
    **Warning Sign:** Queries enter the discussion only to be ruled out. \
    **Consequence:** Readers spend time evaluating an unsupported alternative.

#### Specimen

The cache holds pages, not queries.

### Example of stating a field requirement

#### Example Introductions

**Records:**
  - **Name:** stating-a-field-requirement \
    **Purpose:** Example to follow \
    **Expected Behavior:** State the obligation once.

#### Specimen

A field is always filled.

### Example of the fault in stating a field requirement

#### Example Introductions

**Records:**
  - **Name:** the-fault-in-stating-a-field-requirement \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** State the obligation once. \
    **Warning Sign:** Both halves impose the same requirement. \
    **Consequence:** A reader must determine whether the halves mean different things.

#### Specimen

A field is always filled and never left empty.

### Example of identifying the writer of a payslip

#### Example Introductions

**Records:**
  - **Name:** identifying-the-writer-of-a-payslip \
    **Purpose:** Example to follow \
    **Expected Behavior:** Name the service responsible for the write.

#### Specimen

The payroll service writes the payslip.

### Example of omitting the writer of a payslip

#### Example Introductions

**Records:**
  - **Name:** omitting-the-writer-of-a-payslip \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Name the responsible service. \
    **Warning Sign:** The sentence names only the output. \
    **Consequence:** A failed write has no identifiable owner.

#### Specimen

The payslip is written.

### Example of making a citation the subject of its rule

#### Example Introductions

**Records:**
  - **Name:** making-a-citation-the-subject-of-its-rule \
    **Purpose:** Example to follow \
    **Expected Behavior:** Make the governed object the subject.

#### Specimen

A citation is written inside a single backtick span.

### Example of identifying a field owner

#### Example Introductions

**Records:**
  - **Name:** identifying-a-field-owner \
    **Purpose:** Example to follow \
    **Expected Behavior:** Name each owner where a pronoun could stand for more than one.

#### Specimen

A definition sets the fields and their defaults. Each instance sets values within what the definition allows.

### Example of the fault in identifying a field owner

#### Example Introductions

**Records:**
  - **Name:** the-fault-in-identifying-a-field-owner \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Name each owner where a pronoun could stand for more than one. \
    **Warning Sign:** The last pronoun could refer to the definition or the instance. \
    **Consequence:** The reader cannot tell which bounds constrain an instance.

#### Specimen

A definition sets its fields and its defaults, and each instance sets its own values within its bounds.

### Example of specifying the capacity an organization needs

#### Example Introductions

**Records:**
  - **Name:** specifying-the-capacity-an-organization-needs \
    **Purpose:** Example to follow \
    **Expected Behavior:** Name the capacity the work requires.

#### Specimen

This requires building an engineering organization that can scale.

### Example of the fault in specifying the capacity an organization needs

#### Example Introductions

**Records:**
  - **Name:** the-fault-in-specifying-the-capacity-an-organization-needs \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Name the capacity the work requires. \
    **Warning Sign:** The qualifiers add no capacity or measurable property. \
    **Consequence:** A reader has to extract the requirement from a string of claims.

#### Specimen

Fundamentally, this is really about deliberately creating a more robust and scalable engineering organization.

### Example of breaking a run of long sentences

#### Example Introductions

**Records:**
  - **Name:** breaking-a-run-of-long-sentences \
    **Purpose:** Example to follow \
    **Expected Behavior:** Give the reader a short statement between explanations.

#### Specimen

A request takes longer when its pages must be fetched from disk. The cache is cold. Each page the request reads can then serve a later request from memory.

### Example of writing a formal negative

#### Example Introductions

**Records:**
  - **Name:** writing-a-formal-negative \
    **Purpose:** Example to follow \
    **Expected Behavior:** Write out the negative in formal prose.

#### Specimen

The rule does not apply.

### Example of contracting a formal negative

#### Example Introductions

**Records:**
  - **Name:** contracting-a-formal-negative \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Write out the negative in formal prose. \
    **Warning Sign:** The negative is contracted. \
    **Consequence:** The prose changes register.

#### Specimen

The rule doesn't apply.

### Example of spelling common terms in American English

#### Example Introductions

**Records:**
  - **Name:** spelling-common-terms-in-american-english \
    **Purpose:** Example to follow \
    **Expected Behavior:** Use the American spellings consistently.

#### Specimen

Write "behavior", "color", "installment" and "organize".

### Example of using American agreement and time expressions

#### Example Introductions

**Records:**
  - **Name:** using-american-agreement-and-time-expressions \
    **Purpose:** Example to follow \
    **Expected Behavior:** Write "agree on" for a shared decision and "agree to" for a proposal. Write "in the future", where British usage writes "in future".

#### Specimen

The user and the builder agree on the goals. The user agrees to the frame. An event happens in the future.

### Example of renaming the queue mid-description

#### Example Introductions

**Records:**
  - **Name:** renaming-the-queue-mid-description \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Keep the same term for one object. \
    **Warning Sign:** The name changes without introducing a second object. \
    **Consequence:** Readers infer that two objects exist.

#### Specimen

One paragraph calls it "the queue". The next calls it "the backlog".

### Example of closing a paragraph with a slogan

#### Example Introductions

**Records:**
  - **Name:** closing-a-paragraph-with-a-slogan \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** End with a statement the reader can apply. \
    **Warning Sign:** The closing line restates the preceding point. \
    **Consequence:** It leaves the reader with no action.

#### Specimen

A rule written in two files is changed in one and missed in the other. Two copies of a rule are not redundancy; they are a defect waiting to happen.

### Example of adding unsupported qualities to a service

#### Example Introductions

**Records:**
  - **Name:** adding-unsupported-qualities-to-a-service \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Claim only the supported property. \
    **Warning Sign:** Nothing supports the claims of reliability and scalability. \
    **Consequence:** Readers may rely on unsupported guarantees.

#### Specimen

A service established to be fast is described as "fast, reliable and scalable".

### Example of hiding a decision in abstract nouns

#### Example Introductions

**Records:**
  - **Name:** hiding-a-decision-in-abstract-nouns \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Name the people and the decision. \
    **Warning Sign:** The sentence names neither the teams nor their agreement on the schema. \
    **Consequence:** The reader cannot identify the decision.

#### Specimen

The billing and orders teams agreed to share one schema for a customer's address. The decision is described as "an enablement of cross-team alignment".
